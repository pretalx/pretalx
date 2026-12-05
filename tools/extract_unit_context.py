"""Static AST context extractor and CFG text formatter for the 400 sampled units.

Reuses ``tools/whitebox/wb_units.py`` to locate each unit accurately via AST,
extracts minimal per-unit context (signature, enclosing class/__init__,
referenced imports, self attributes, calls, Django/time/config dependencies),
and converts ``reports/whitebox/data/cfg_400.json`` into numbered-node text CFGs.
"""

from __future__ import annotations

import ast
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "whitebox"))

import wb_units  # noqa: E402


def _short_line(text: str, limit: int = 88) -> str:
    cleaned = " ".join(text.strip().split())
    if len(cleaned) <= limit:
        return cleaned
    return cleaned[: limit - 1] + "…"


def get_source_with_lines(unit: wb_units.Unit) -> str:
    text, _ = wb_units.parse_file(unit.path)
    lines = text.splitlines()
    out = []
    for lineno in range(unit.start, unit.end + 1):
        code = lines[lineno - 1] if 1 <= lineno <= len(lines) else ""
        out.append(f"{lineno:>4} | {code}")
    return "\n".join(out)


def _find_enclosing_class(tree: ast.AST, target: ast.AST) -> ast.ClassDef | None:
    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef):
            for child in node.body:
                if child is target:
                    return node
    return None


def _format_signature(fn: ast.FunctionDef | ast.AsyncFunctionDef) -> str:
    prefix = "async def" if isinstance(fn, ast.AsyncFunctionDef) else "def"
    args_str = ast.unparse(fn.args)
    ret = f" -> {ast.unparse(fn.returns)}" if fn.returns else ""
    return f"{prefix} {fn.name}({args_str}){ret}"


def _collect_module_imports(tree: ast.Module) -> dict[str, str]:
    """Map imported local symbol name -> full import statement."""
    mapping: dict[str, str] = {}
    for stmt in tree.body:
        if isinstance(stmt, ast.Import):
            for alias in stmt.names:
                as_name = alias.asname or alias.name.split(".")[0]
                mapping[as_name] = f"import {alias.name}" + (
                    f" as {alias.asname}" if alias.asname else ""
                )
        elif isinstance(stmt, ast.ImportFrom):
            mod = "." * stmt.level + (stmt.module or "")
            for alias in stmt.names:
                as_name = alias.asname or alias.name
                mapping[as_name] = f"from {mod} import {alias.name}" + (
                    f" as {alias.asname}" if alias.asname else ""
                )
    return mapping


def _collect_module_constants(tree: ast.Module) -> dict[str, str]:
    """Map module-level class/constant names -> short source snippet."""
    snippets: dict[str, str] = {}
    for stmt in tree.body:
        if isinstance(stmt, ast.ClassDef):
            snippets[stmt.name] = f"class {stmt.name}(...)"
        elif isinstance(stmt, ast.Assign):
            for target in stmt.targets:
                if isinstance(target, ast.Name):
                    snippets[target.id] = _short_line(ast.unparse(stmt), 110)
    return snippets


def extract_context(unit: wb_units.Unit, batch_map: dict[str, str]) -> dict:
    text, tree = wb_units.parse_file(unit.path)
    fn = unit.node
    decorators = [ast.unparse(d) for d in fn.decorator_list]
    cls = _find_enclosing_class(tree, fn)

    if fn.name == "__init__" and cls is not None:
        kind = "hàm khởi tạo (__init__)"
    elif any("property" in d for d in decorators):
        kind = "thuộc tính (@property / @cached_property)"
    elif cls is not None:
        kind = "phương thức"
    else:
        kind = "hàm"

    class_info = None
    if cls is not None:
        bases = [ast.unparse(b) for b in cls.bases]
        init_fn = next(
            (
                child
                for child in cls.body
                if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef))
                and child.name == "__init__"
            ),
            None,
        )
        class_info = {
            "name": cls.name,
            "bases": bases,
            "init_signature": _format_signature(init_fn) if init_fn else None,
        }

    names_used: set[str] = set()
    self_attrs: set[str] = set()
    calls: set[str] = set()
    for node in ast.walk(fn):
        if isinstance(node, ast.Name):
            names_used.add(node.id)
        elif isinstance(node, ast.Attribute):
            if isinstance(node.value, ast.Name) and node.value.id == "self":
                self_attrs.add(node.attr)
        elif isinstance(node, ast.Call):
            try:
                calls.add(_short_line(ast.unparse(node.func), 60))
            except Exception:
                pass

    module_imports = _collect_module_imports(tree)
    used_imports = sorted({module_imports[n] for n in names_used if n in module_imports})

    module_consts = _collect_module_constants(tree)
    used_consts = {
        n: module_consts[n]
        for n in sorted(names_used)
        if n in module_consts and (cls is None or n != cls.name)
    }

    body_text = "\n".join(text.splitlines()[unit.start - 1 : unit.end])
    env_hints = []
    if "now(" in body_text or "timezone" in body_text:
        env_hints.append("Thời gian hiện tại (cố định bằng @freeze_time)")
    if "get_feature_flag" in body_text or ".settings" in body_text:
        env_hints.append("Cấu hình / cờ tính năng của sự kiện")
    if "gettext" in body_text or "_(" in body_text or "translation" in body_text:
        env_hints.append("Ngôn ngữ / chuỗi dịch (translation)")
    if ".objects" in body_text or ".filter(" in body_text or ".save(" in body_text:
        env_hints.append("Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)")
    if "request" in body_text:
        env_hints.append("Đối tượng HTTP request (có thể tạo bằng make_request)")

    module_import_path = (
        unit.source_file.replace("src/", "").replace(".py", "").replace("/", ".")
    )
    return {
        "uid": unit.uid,
        "qualified_name": unit.name,
        "unit_type": kind,
        "source_file": unit.source_file,
        "short_file": unit.short_file,
        "module_import": module_import_path,
        "line_start": unit.def_line,
        "line_end": unit.end,
        "cc": unit.cc,
        "batch": batch_map.get(unit.uid, ""),
        "signature": _format_signature(fn),
        "decorators": decorators,
        "docstring": ast.get_docstring(fn) or "",
        "enclosing_class": class_info,
        "imports_referenced": used_imports,
        "module_symbols_referenced": used_consts,
        "self_attributes_accessed": sorted(self_attrs),
        "calls_made": sorted(calls),
        "environment_dependencies": env_hints,
    }


def format_context_for_spec(ctx: dict) -> str:
    lines = [
        f"- Chữ ký: `{ctx['signature']}`",
        f"- Đường dẫn import: `{ctx['module_import']}`",
    ]
    if ctx["decorators"]:
        lines.append(f"- Decorator: `{', '.join(ctx['decorators'])}`")
    if ctx["enclosing_class"]:
        c = ctx["enclosing_class"]
        bases = ", ".join(c["bases"]) if c["bases"] else "object"
        lines.append(f"- Thuộc lớp: `{c['name']}({bases})`")
        if c["init_signature"]:
            lines.append(f"- Hàm khởi tạo của lớp: `{c['init_signature']}`")
    if ctx["self_attributes_accessed"]:
        attrs = ", ".join(f"`self.{a}`" for a in ctx["self_attributes_accessed"][:20])
        lines.append(f"- Thuộc tính `self` được đọc/gán: {attrs}")
    if ctx["calls_made"]:
        calls = ", ".join(f"`{c}`" for c in ctx["calls_made"][:20])
        lines.append(f"- Hàm/phương thức được gọi: {calls}")
    if ctx["imports_referenced"]:
        lines.append("- Import liên quan trực tiếp trong tệp nguồn:")
        for imp in ctx["imports_referenced"][:15]:
            lines.append(f"  - `{imp}`")
    if ctx["environment_dependencies"]:
        lines.append(
            "- Phụ thuộc môi trường: " + "; ".join(ctx["environment_dependencies"])
        )
    return "\n".join(lines)


def format_context_for_bb(ctx: dict) -> str:
    lines = [
        f"- Đường dẫn import: `{ctx['module_import']}`",
        f"- Chữ ký gọi: `{ctx['signature']}`",
    ]
    if ctx["enclosing_class"]:
        c = ctx["enclosing_class"]
        lines.append(f"- Tạo/truyền đối tượng lớp `{c['name']}`")
        if c["init_signature"]:
            lines.append(f"  - Hàm khởi tạo: `{c['init_signature']}`")
    if ctx["decorators"]:
        lines.append(f"- Decorator: `{', '.join(ctx['decorators'])}`")
    if ctx["environment_dependencies"]:
        lines.append(
            "- Lưu ý môi trường & dữ liệu: " + "; ".join(ctx["environment_dependencies"])
        )
    return "\n".join(lines)


def format_context_for_wb(ctx: dict) -> str:
    lines = [
        f"- Đường dẫn import: `{ctx['module_import']}`",
        f"- Chữ ký gọi: `{ctx['signature']}`",
    ]
    if ctx["enclosing_class"]:
        c = ctx["enclosing_class"]
        lines.append(f"- Phương thức của lớp `{c['name']}`")
        if c["init_signature"]:
            lines.append(f"  - Hàm khởi tạo gốc: `{c['init_signature']}`")
    if any("property" in d for d in ctx["decorators"]):
        lines.append(
            "- Nếu dùng đối tượng giả lập (`SimpleNamespace`), có thể gọi qua `<Class>.<tên_thuộc_tinh>.func(obj)` (với `@cached_property`) hoặc `fget(obj)` (với `@property`)."
        )
    if ctx["environment_dependencies"]:
        lines.append(
            "- Phụ thuộc cần chuẩn bị hoặc giả lập: "
            + "; ".join(ctx["environment_dependencies"])
        )
    else:
        lines.append(
            "- Có thể truyền dữ liệu Python trực tiếp hoặc đối tượng nhẹ (`SimpleNamespace`, `MagicMock`) mà không cần DB."
        )
    return "\n".join(lines)


def format_cfg_text(cfg: dict, unit: wb_units.Unit) -> str:
    """Convert a cfg_400.json entry into numbered-node text CFG."""
    text, _ = wb_units.parse_file(unit.path)
    src_lines = text.splitlines()

    def block_num(bid: str) -> str:
        if bid in ("START", "EXIT"):
            return bid
        return bid[1:] if bid.startswith("B") else bid

    blocks = cfg["blocks"]
    edges = cfg["edges"]
    out_edges: dict[str, list[dict]] = {}
    for e in edges:
        out_edges.setdefault(e["from"], []).append(e)

    n_branches = len(cfg["branch_arcs"])
    n_decisions = len(cfg["branch_lines"])
    header = (
        f"Số điểm rẽ nhánh: {n_decisions} (Tổng nhánh C2: {n_branches}; "
        f"N = {cfg['nodes']}, E = {cfg['edge_count']}, V(G) = {cfg['vg']})"
    )
    if n_branches == 0:
        header += "\nGhi chú: coverage.py không ghi nhận nhánh giữa các dòng (C2 = N/A); xem danh sách điều kiện con bên dưới."

    out = [header, ""]
    start_edges = out_edges.get("START", [])
    if start_edges:
        out.append(f"START → {block_num(start_edges[0]['to'])}")

    for blk in blocks:
        bid = blk["id"]
        if bid in ("START", "EXIT"):
            continue
        num = block_num(bid)
        lines_in_blk = [ln for ln in blk["lines"] if isinstance(ln, int)]
        if len(lines_in_blk) == 1:
            ln = lines_in_blk[0]
            code = _short_line(src_lines[ln - 1]) if 1 <= ln <= len(src_lines) else ""
            body = f"L{ln}: {code}"
        else:
            first_ln, last_ln = lines_in_blk[0], lines_in_blk[-1]
            c_first = _short_line(src_lines[first_ln - 1], 45)
            c_last = _short_line(src_lines[last_ln - 1], 45)
            body = f"L{first_ln}–{last_ln}: {c_first} … {c_last}"

        outs = out_edges.get(bid, [])
        if len(outs) == 1:
            arrow = f"→ {block_num(outs[0]['to'])}"
        elif len(outs) >= 2:
            parts = []
            for e in outs:
                lbl = (e["label"] or "nhánh").lower()
                parts.append(f"{lbl} → {block_num(e['to'])}")
            arrow = "   ".join(parts)
        else:
            arrow = ""
        out.append(f"{num:<3} {body}   {arrow}".rstrip())

    if cfg["branch_arcs"]:
        out.append("")
        out.append("Danh sách nhánh C2 cần phủ:")
        for idx, arc in enumerate(cfg["branch_arcs"], 1):
            to_lbl = "thoát hàm" if arc["to"] == "EXIT" else f"L{arc['to']}"
            out.append(f"  {idx}. L{arc['from']}→{to_lbl} ({arc['label']})")

    return "\n".join(out)


def load_batch_map() -> dict[str, str]:
    mapping: dict[str, str] = {}
    units_dir = ROOT / "reports" / "blackbox" / "theo_lo" / "units"
    for f in sorted(units_dir.glob("*.csv")):
        batch = f.stem
        with f.open(encoding="utf-8-sig", newline="") as fh:
            for row in csv.DictReader(fh):
                uid = (row.get("uid") or "").strip()
                if uid:
                    mapping[uid] = batch
    return mapping


if __name__ == "__main__":
    units = wb_units.load_units()
    cfg_list = json.loads(
        (ROOT / "reports" / "whitebox" / "data" / "cfg_400.json").read_text(
            encoding="utf-8"
        )
    )
    cfg_by_uid = {c["uid"]: c for c in cfg_list}
    batch_map = load_batch_map()
    sample = next(u for u in units if u.uid == "U038")
    ctx = extract_context(sample, batch_map)
    print(json.dumps(ctx, ensure_ascii=False, indent=2))
    print("\n--- CFG ---")
    print(format_cfg_text(cfg_by_uid["U038"], sample))
