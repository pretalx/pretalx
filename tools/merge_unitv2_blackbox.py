"""Merge Unit_v2 split Black-box suites (bo_test_phan_hoach + bo_test_bien)
into ONE unified Black-box suite per unit (bo_test_hop_den) aligned with
Giao trinh Kiem thu Phan mem (UET-VNU, Chapter 5):
  - Weak Equivalence Class Testing (5.3.2.1) + Robust BVA (5.2.2.1, Fig. 5.4)
  - Explicit nom, step epsilon, OFAT, input-only scope, NO mutation testing.

Outputs for all 400 units (V2-001..V2-400):
  - kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_xxx_<slug>.py (400 files)
  - units_v2/V2-xxx/bo_test_hop_den.md & bo_test_hop_den.csv
  - Updated units_v2/V2-xxx/context.json (v2_test_files: {"hop_den", "c2"})
  - Removes obsolete split v2 dirs/files ONLY (leaves v1 Unit/ and units/ untouched).
"""

from __future__ import annotations

import ast
import csv
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UNITS_V2_DIR = ROOT / "units_v2"
UNIT_V2_TESTS = ROOT / "kiemthu_tests" / "Unit_v2"
EP_DIR = UNIT_V2_TESTS / "bo_test_phan_hoach"
BVA_DIR = UNIT_V2_TESTS / "bo_test_bien"
UNIFIED_DIR = UNIT_V2_TESTS / "bo_test_hop_den"


def _strip_md_ticks(s: str) -> str:
    s = (s or "").strip()
    if s.startswith("`") and s.endswith("`") and s.count("`") == 2:
        return s[1:-1].strip()
    return s


def _md_escape(s: str) -> str:
    return (s or "").replace("|", "\\|").replace("\r\n", " ").replace("\n", " ").strip()


def _infer_type_and_eps(var_name: str, valid_p: str, bounds: str) -> tuple[str, str]:
    text = f"{var_name} {valid_p} {bounds}".lower()
    if any(k in text for k in ("decimal", "float", "price", "amount", "score", "ratio", "weight", "0.01")):
        return "float / Decimal (ε = 0.01)", "giá trị giữa miền (2 chữ số thập phân)"
    if any(k in text for k in ("datetime", "timestamp", "start", "end", "deadline")):
        return "datetime (ε = 1 giây)", "mốc thời gian giữa khoảng hợp lệ"
    if any(k in text for k in ("date_from", "date_to", "delta", "ngày", "date")):
        return "date (ε = 1 ngày)", "mốc ngày giữa miền hợp lệ"
    if any(k in text for k in ("bool", "true", "false", "flag", "anonymise", "has_", "is_")):
        if not any(k in text for k in ("len(", "số ", "count", "int", "0", "1", "2")):
            return "bool (không có cận biên)", "False / True (theo đặc tả)"
    if any(k in text for k in ("str", "len(", "ký tự", "char", "slug", "email", "name", "title")):
        return "str / độ dài (ε = 1 ký tự)", "chuỗi hợp lệ giữa miền"
    if any(k in text for k in ("list", "set", "queryset", "số ", "count", "options", "locales", "types", "teams", "items", "slots")):
        return "collection / int (ε = 1 phần tử)", "kích thước giữa miền hợp lệ"
    if any(k in text for k in ("int", "pk", "id", "index", "max", "min", "limit", "duration", "offset", "page")):
        return "int (ε = 1)", "giá trị nguyên giữa miền hợp lệ"
    return "domain / object (phân hoạch)", "giá trị hợp lệ mặc định (xem Precondition)"


def _parse_ep_csv(path: Path) -> tuple[list[dict], list[dict]]:
    """Parse bo_test_phan_hoach.csv -> (partition_rows, tc_rows)."""
    if not path.is_file():
        return [], []
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))

    part_rows: list[dict] = []
    tc_rows: list[dict] = []
    mode = None
    headers: list[str] = []

    for r in rows:
        if not any(c.strip() for c in r):
            continue
        first = r[0].strip()
        joined = ",".join(c.strip().lower() for c in r)
        if first.startswith("===") or first.startswith("#"):
            if "partition test case" in joined or "test case" in joined:
                mode = "tc_wait_hdr"
            elif "equivalence" in joined or "phân hoạch" in joined or "bảng 1" in joined:
                mode = "part_wait_hdr"
            continue
        if "input variable" in joined and "valid partitions" in joined:
            mode = "part"
            headers = [c.strip().lower() for c in r]
            continue
        if "test case id" in joined or "mã tc" in joined:
            mode = "tc"
            headers = [c.strip().lower() for c in r]
            continue

        def _get(row: list[str], *keys: str) -> str:
            for k in keys:
                for idx, h in enumerate(headers):
                    if k in h and idx < len(row):
                        return row[idx].strip()
            return ""

        if mode == "part":
            var = _strip_md_ticks(_get(r, "input variable", "biến"))
            if not var:
                continue
            part_rows.append(
                {
                    "var": var,
                    "valid": _get(r, "valid partition"),
                    "invalid": _get(r, "invalid partition") or "-",
                    "boundaries": _get(r, "selected boundar", "biên"),
                }
            )
        elif mode == "tc":
            tc_id = _get(r, "test case id", "mã tc")
            if not tc_id:
                continue
            tc_rows.append(
                {
                    "id": tc_id,
                    "technique": _get(r, "technique") or "Phân hoạch yếu",
                    "target": _get(r, "partition / boundary", "partition", "variable"),
                    "pre": _get(r, "precondition") or "-",
                    "inp": _get(r, "input"),
                    "eo": _get(r, "expected output", "eo"),
                    "ro": _get(r, "actual output", "ro") or "Đúng như kết quả mong đợi",
                    "result": _get(r, "result", "pass/fail") or "Pass",
                }
            )
    return part_rows, tc_rows


def _parse_bva_csv(path: Path) -> tuple[list[dict], list[dict]]:
    """Parse bo_test_bien.csv -> (bva_var_rows, bva_tc_rows)."""
    if not path.is_file():
        return [], []
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))

    var_rows: list[dict] = []
    tc_rows: list[dict] = []
    mode = None
    headers: list[str] = []

    for r in rows:
        if not any(c.strip() for c in r):
            continue
        first = r[0].strip()
        joined = ",".join(c.strip().lower() for c in r)
        if first.startswith("===") or first.startswith("#"):
            if "test case" in joined or "bảng 2" in joined:
                mode = "tc_wait_hdr"
            elif "bảng 1" in joined or "norm" in joined:
                mode = "var_wait_hdr"
            continue
        if "input variable" in joined and ("norm" in joined or "step" in joined):
            mode = "var"
            headers = [c.strip().lower() for c in r]
            continue
        if "test case id" in joined or "mã tc" in joined:
            mode = "tc"
            headers = [c.strip().lower() for c in r]
            continue

        def _get(row: list[str], *keys: str) -> str:
            for k in keys:
                for idx, h in enumerate(headers):
                    if k in h and idx < len(row):
                        return row[idx].strip()
            return ""

        if mode == "var":
            var = _strip_md_ticks(_get(r, "input variable", "biến"))
            if not var:
                continue
            var_rows.append(
                {
                    "var": var,
                    "type_eps": _get(r, "type & step", "type"),
                    "nom": _get(r, "norm"),
                    "boundaries": _get(r, "selected robust", "tested boundary", "boundary"),
                    "scope": _get(r, "scope"),
                }
            )
        elif mode == "tc":
            tc_id = _get(r, "test case id", "mã tc")
            if not tc_id:
                continue
            var_ut = _strip_md_ticks(_get(r, "variable under test"))
            bnd = _get(r, "boundary (b", "partition / boundary", "boundary")
            target = f"{var_ut}: {bnd}" if var_ut and var_ut.lower() not in bnd.lower() else (bnd or var_ut)
            tc_rows.append(
                {
                    "id": tc_id,
                    "technique": _get(r, "technique") or "Biên mạnh (Robust BVA)",
                    "target": target,
                    "pre": _get(r, "precondition") or "-",
                    "inp": _get(r, "input"),
                    "eo": _get(r, "expected output", "eo"),
                    "ro": _get(r, "actual output", "ro") or "Đúng như kết quả mong đợi",
                    "result": _get(r, "result", "pass/fail") or "Pass",
                }
            )
    return var_rows, tc_rows


def _combine_var_rows(ep_vars: list[dict], bva_vars: list[dict]) -> list[dict]:
    """Merge EP variable table and BVA variable table into one clean unified table."""
    bva_map: dict[str, dict] = {}
    for bv in bva_vars:
        key = bv["var"].lower().strip()
        bva_map[key] = bv

    unified: list[dict] = []
    matched_bva: set[str] = set()

    for ev in ep_vars:
        vname = ev["var"]
        vkey = vname.lower().strip()
        bv = bva_map.get(vkey)
        if bv is None:
            # Fuzzy substring match (e.g., 'số event.content_locales' <-> 'event.content_locales')
            for bk, bval in bva_map.items():
                if bk and (bk in vkey or vkey in bk):
                    bv = bval
                    matched_bva.add(bk)
                    break
        else:
            matched_bva.add(vkey)

        if bv is not None:
            type_eps = bv["type_eps"] or _infer_type_and_eps(vname, ev["valid"], ev["boundaries"])[0]
            nom = bv["nom"] or _infer_type_and_eps(vname, ev["valid"], ev["boundaries"])[1]
            bounds = bv["boundaries"] or ev["boundaries"] or "Không có biên số – chỉ phân hoạch"
            has_bva = (
                "không có biên" not in bounds.lower()
                and bounds.strip() not in ("-", "—", "")
                and "chỉ phân hoạch" not in (bv.get("scope") or "").lower()
            )
        else:
            type_eps, nom = _infer_type_and_eps(vname, ev["valid"], ev["boundaries"])
            bounds = ev["boundaries"] or "Không có biên số – chỉ phân hoạch"
            has_bva = (
                "không có biên" not in bounds.lower()
                and bounds.strip() not in ("-", "—", "")
            )

        unified.append(
            {
                "var": vname,
                "type_eps": type_eps,
                "nom": nom,
                "valid": ev["valid"] or "-",
                "invalid": ev["invalid"] or "-",
                "boundaries": bounds,
                "has_bva": has_bva,
            }
        )

    for bk, bv in bva_map.items():
        if bk in matched_bva:
            continue
        bounds = bv["boundaries"] or "Không có biên số – chỉ phân hoạch"
        has_bva = (
            "không có biên" not in bounds.lower()
            and bounds.strip() not in ("-", "—", "")
            and "chỉ phân hoạch" not in (bv.get("scope") or "").lower()
        )
        unified.append(
            {
                "var": bv["var"],
                "type_eps": bv["type_eps"] or "int / domain",
                "nom": bv["nom"] or "giá trị giữa miền hợp lệ",
                "valid": "-",
                "invalid": "-",
                "boundaries": bounds,
                "has_bva": has_bva,
            }
        )

    return unified


def _extract_top_level_stmts(src: str) -> tuple[list[str], list[tuple[ast.stmt, str]]]:
    """Return (future_imports, [(node, exact_source_text), ...]) excluding module docstring."""
    lines = src.splitlines(keepends=True)
    tree = ast.parse(src)
    futures: list[str] = []
    stmts: list[tuple[ast.stmt, str]] = []

    for idx, node in enumerate(tree.body):
        # Skip leading module docstring
        if (
            idx == 0
            and isinstance(node, ast.Expr)
            and isinstance(node.value, ast.Constant)
            and isinstance(node.value.value, str)
        ):
            continue
        start_line = node.lineno
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and node.decorator_list:
            start_line = min(d.lineno for d in node.decorator_list)
        end_line = node.end_lineno or start_line
        seg = "".join(lines[start_line - 1 : end_line]).rstrip()
        if isinstance(node, ast.ImportFrom) and node.module == "__future__":
            futures.append(seg)
        else:
            stmts.append((node, seg))
    return futures, stmts


def _norm_code(seg: str) -> str:
    return re.sub(r"\s+", " ", seg.strip())


def _defined_names_of(node: ast.stmt) -> list[str]:
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
        return [node.name]
    if isinstance(node, ast.Assign):
        names: list[str] = []
        for t in node.targets:
            if isinstance(t, ast.Name):
                names.append(t.id)
        return names
    if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
        return [node.target.id]
    return []


def _rename_identifiers_in_code(seg: str, rename_map: dict[str, str]) -> str:
    """Safely rename whole-word identifiers in Python code segment using tokenize."""
    if not rename_map:
        return seg
    import io
    import tokenize

    out_tokens = []
    reader = io.StringIO(seg).readline
    for tok in tokenize.generate_tokens(reader):
        if tok.type == tokenize.NAME and tok.string in rename_map:
            out_tokens.append((tok.type, rename_map[tok.string], tok.start, tok.end, tok.line))
        else:
            out_tokens.append(tok)
    return tokenize.untokenize(out_tokens)


def _merge_py_files(
    uid: str,
    qname: str,
    unified_vars: list[dict],
    ep_py: Path,
    bva_py: Path | None,
) -> tuple[str, list[str]]:
    """Merge EP python test file and optional BVA python test file into one clean module."""
    bva_var_names = [v["var"] for v in unified_vars if v["has_bva"]]
    ep_only_names = [v["var"] for v in unified_vars if not v["has_bva"]]

    doc_lines = [
        f'"""{uid} ({qname}) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).',
        "",
        "Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):",
    ]
    if bva_var_names:
        doc_lines.append("  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): " + ", ".join(bva_var_names))
    else:
        doc_lines.append("  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.")
    if ep_only_names:
        doc_lines.append("  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): " + ", ".join(ep_only_names))
    doc_lines.extend(
        [
            "Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)",
            "kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.",
            '"""',
        ]
    )
    docstring = "\n".join(doc_lines)

    ep_src = ep_py.read_text(encoding="utf-8")
    ep_futures, ep_stmts = _extract_top_level_stmts(ep_src)

    if bva_py is None or not bva_py.is_file():
        parts = [docstring]
        if ep_futures:
            parts.append("\n".join(dict.fromkeys(ep_futures)))
        parts.append("\n\n".join(seg for _, seg in ep_stmts))
        return "\n\n".join(p for p in parts if p) + "\n", []

    bva_src = bva_py.read_text(encoding="utf-8")
    bva_futures, bva_stmts = _extract_top_level_stmts(bva_src)

    all_futures = list(dict.fromkeys(ep_futures + bva_futures))

    seen_norms: set[str] = set()
    ep_defs: dict[str, str] = {}
    ep_imports: list[str] = []
    ep_body: list[str] = []

    for node, seg in ep_stmts:
        nc = _norm_code(seg)
        if nc in seen_norms:
            continue
        seen_norms.add(nc)
        for nm in _defined_names_of(node):
            ep_defs[nm] = nc
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            ep_imports.append(seg)
        else:
            ep_body.append(seg)

    # Identify colliding non-identical definitions in bva_stmts
    rename_map: dict[str, str] = {}
    collisions: list[str] = []
    for node, seg in bva_stmts:
        nc = _norm_code(seg)
        if nc in seen_norms:
            continue
        for nm in _defined_names_of(node):
            if nm == "pytestmark":
                continue
            if nm in ep_defs and ep_defs[nm] != nc:
                new_nm = f"{nm}_bva"
                while new_nm in ep_defs:
                    new_nm += "_bva"
                rename_map[nm] = new_nm
                collisions.append(f"{nm}->{new_nm}")

    bva_imports: list[str] = []
    bva_body: list[str] = []
    for node, seg in bva_stmts:
        nc = _norm_code(seg)
        if nc in seen_norms:
            continue
        if isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == "pytestmark" for t in node.targets
        ):
            if "pytestmark" in ep_defs:
                continue
        seen_norms.add(nc)
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            bva_imports.append(seg)
        else:
            if rename_map:
                seg = _rename_identifiers_in_code(seg, rename_map)
            bva_body.append(seg)

    sections: list[str] = [docstring]
    if all_futures:
        sections.append("\n".join(all_futures))
    all_imports = ep_imports + bva_imports
    if all_imports:
        sections.append("\n".join(all_imports))
    if ep_body:
        sections.append("# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===\n\n" + "\n\n".join(ep_body))
    if bva_body:
        sections.append("# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===\n\n" + "\n\n".join(bva_body))

    merged = "\n\n".join(sections) + "\n"
    # Verify valid Python syntax
    ast.parse(merged)
    return merged, collisions


def _write_unified_docs(
    u_dir: Path,
    uid: str,
    qname: str,
    src_file: str,
    test_rel: str,
    unified_vars: list[dict],
    all_tcs: list[dict],
) -> None:
    bva_vars = [v for v in unified_vars if v["has_bva"]]
    ep_only = [v for v in unified_vars if not v["has_bva"]]

    # 1. Markdown
    md: list[str] = [
        f"# Bộ kiểm thử Hộp đen hợp nhất — {uid} (`{qname}`)",
        "",
        f"- **File nguồn:** `{src_file}`",
        f"- **File pytest hộp đen:** `{test_rel}`",
        "- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**",
        "  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).",
        "  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.",
        "  - **Không cấy lỗi (no mutation testing).**",
        "",
        "## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)",
        "",
        "- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).",
    ]
    if bva_vars:
        md.append("- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**")
        for v in bva_vars:
            md.append(
                f"  - `{v['var']}` — Kiểu/bước: `{v['type_eps']}`, `nom`: `{v['nom']}`, Biên & cận biên: {v['boundaries']}."
            )
    else:
        md.append("- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.")
    if ep_only:
        ep_list = ", ".join(f"`{v['var']}`" for v in ep_only)
        md.append(f"- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** {ep_list}.")

    md.extend(
        [
            "",
            "## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)",
            "",
            "| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |",
            "|---|---|---|---|---|---|",
        ]
    )
    for v in unified_vars:
        md.append(
            f"| `{_md_escape(v['var'])}` | {_md_escape(v['type_eps'])} | {_md_escape(v['nom'])} | "
            f"{_md_escape(v['valid'])} | {_md_escape(v['invalid'])} | {_md_escape(v['boundaries'])} |"
        )

    md.extend(
        [
            "",
            f"## 3. Bảng Test Case Hộp đen hợp nhất ({len(all_tcs)} ca)",
            "",
            "| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |",
            "|---|---|---|---|---|---|---|---|",
        ]
    )
    for tc in all_tcs:
        md.append(
            f"| `{_md_escape(tc['id'])}` | {_md_escape(tc['technique'])} | {_md_escape(tc['target'])} | "
            f"{_md_escape(tc['pre'])} | {_md_escape(tc['inp'])} | {_md_escape(tc['eo'])} | "
            f"{_md_escape(tc['ro'])} | **{tc['result']}** |"
        )

    (u_dir / "bo_test_hop_den.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    # 2. CSV
    with (u_dir / "bo_test_hop_den.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["=== UNIFIED BLACK-BOX VARIABLE ANALYSIS (PHÂN TÍCH BIẾN: NOM - PHÂN HOẠCH - BIÊN MẠNH) ==="])
        w.writerow(
            [
                "Input Variable",
                "Type & Step (ε)",
                "nom",
                "Valid Partitions",
                "Invalid Partitions",
                "Robust Boundaries (min-, min, min+, max-, max, max+)",
            ]
        )
        for v in unified_vars:
            w.writerow([v["var"], v["type_eps"], v["nom"], v["valid"], v["invalid"], v["boundaries"]])
        w.writerow([])
        w.writerow(["=== UNIFIED BLACK-BOX TEST CASES (BẢNG TEST CASE HỘP ĐEN HỢP NHẤT) ==="])
        w.writerow(
            [
                "Test Case ID",
                "Technique",
                "Variable / Partition / Boundary",
                "Precondition",
                "Input",
                "EO",
                "RO (Actual Output)",
                "Result",
            ]
        )
        for tc in all_tcs:
            w.writerow([tc["id"], tc["technique"], tc["target"], tc["pre"], tc["inp"], tc["eo"], tc["ro"], tc["result"]])


def main() -> None:
    UNIFIED_DIR.mkdir(parents=True, exist_ok=True)
    # Remove any stale files in UNIFIED_DIR
    for old in UNIFIED_DIR.glob("test_V2_*.py"):
        old.unlink()

    u_dirs = sorted(p for p in UNITS_V2_DIR.iterdir() if p.is_dir() and p.name.startswith("V2-"))
    assert len(u_dirs) == 400, f"Expected 400 V2 dirs, got {len(u_dirs)}"

    merged_count = 0
    with_bva_count = 0
    total_tcs = 0
    collision_log: list[str] = []

    for u_dir in u_dirs:
        uid = u_dir.name
        ctx_path = u_dir / "context.json"
        ctx = json.loads(ctx_path.read_text(encoding="utf-8"))
        qname = ctx["qualified_name"]
        src_file = ctx["source_file"]
        v2_files = ctx.get("v2_test_files", {})

        ep_rel = v2_files.get("phan_hoach", "")
        bva_rel = v2_files.get("bien", "")
        c2_rel = v2_files.get("c2", "")

        ep_py = ROOT / ep_rel if ep_rel else next(EP_DIR.glob(f"test_{uid.replace('-', '_')}_*.py"))
        bva_py = (ROOT / bva_rel) if bva_rel and (ROOT / bva_rel).is_file() else None

        ep_vars, ep_tcs = _parse_ep_csv(u_dir / "bo_test_phan_hoach.csv")
        bva_vars, bva_tcs = _parse_bva_csv(u_dir / "bo_test_bien.csv")
        unified_vars = _combine_var_rows(ep_vars, bva_vars)

        # Deduplicate test case IDs if any overlap (keep order: EP then BVA)
        seen_ids: set[str] = set()
        all_tcs: list[dict] = []
        for tc in ep_tcs + bva_tcs:
            if tc["id"] in seen_ids:
                continue
            seen_ids.add(tc["id"])
            all_tcs.append(tc)

        merged_src, collisions = _merge_py_files(uid, qname, unified_vars, ep_py, bva_py)
        if collisions:
            collision_log.append(f"{uid}: {', '.join(collisions)}")

        out_py = UNIFIED_DIR / ep_py.name
        out_py.write_text(merged_src, encoding="utf-8")
        test_rel = f"kiemthu_tests/Unit_v2/bo_test_hop_den/{out_py.name}"

        _write_unified_docs(u_dir, uid, qname, src_file, test_rel, unified_vars, all_tcs)

        # Update context.json to 2 suites: hop_den + c2
        ctx["v2_test_files"] = {
            "hop_den": test_rel,
            "c2": c2_rel,
        }
        ctx_path.write_text(json.dumps(ctx, ensure_ascii=False, indent=2), encoding="utf-8")

        # Remove old split docs in units_v2/V2-xxx/
        for old_doc in (
            "bo_test_phan_hoach.md",
            "bo_test_phan_hoach.csv",
            "bo_test_bien.md",
            "bo_test_bien.csv",
        ):
            p = u_dir / old_doc
            if p.exists():
                p.unlink()

        merged_count += 1
        if bva_py is not None:
            with_bva_count += 1
        total_tcs += len(all_tcs)

    # Remove old split test directories in Unit_v2 ONLY (keep v1 Unit/ untouched)
    if EP_DIR.exists():
        shutil.rmtree(EP_DIR)
    if BVA_DIR.exists():
        shutil.rmtree(BVA_DIR)

    print(f"Merged {merged_count}/400 units ({with_bva_count} had BVA + EP, {merged_count - with_bva_count} EP-only).")
    print(f"Total unified Black-box test cases in CSV/MD: {total_tcs}")
    print(f"Renamed identifier collisions: {len(collision_log)}")
    for line in collision_log[:20]:
        print("  ", line)


if __name__ == "__main__":
    main()
