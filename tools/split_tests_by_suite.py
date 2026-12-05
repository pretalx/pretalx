"""Split black-box and white-box tests into 4 per-unit suites by test technique.

Creates inside ``kiemthu_tests/Unit/``:
  - ``bo_test_phan_hoach/test_Uxxx_<unit>.py``  (Equivalence partitioning: 400 units, 1910 TCs)
  - ``bo_test_bien/test_Uxxx_<unit>.py``        (Boundary values: 212 units, 313 TCs)
  - ``bo_test_can_bien/test_Uxxx_<unit>.py``    (Adjacent boundary values: 212 units, 404 TCs)
  - ``bo_test_c2/test_Uxxx_<unit>.py``          (White-box C2: 400 units)
"""

from __future__ import annotations

import ast
import copy
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "whitebox"))

import wb_units  # noqa: E402

UNIT_ROOT = ROOT / "kiemthu_tests" / "Unit"
BB_ROOT = UNIT_ROOT / "blackbox"
WB_ROOT = UNIT_ROOT / "whitebox"

OUT_SUITES = {
    "Phân hoạch": (UNIT_ROOT / "bo_test_phan_hoach", {"Phân hoạch"}),
    "Biên & Cận biên": (UNIT_ROOT / "bo_test_bien", {"Biên", "Cận biên"}),
}
OUT_C2 = UNIT_ROOT / "bo_test_c2"

TC_RE = re.compile(r"(U\d{3})[-_]BB")
TC_NAME_RE = re.compile(r"(U\d{3})[-_]BB[-_](\d{2})")


def safe_unit_slug(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9_]+", "_", name).strip("_")


def unit_test_filename(uid: str, name: str) -> str:
    return f"test_{uid}_{safe_unit_slug(name)}.py"


def _load_bb_tech_map() -> dict[str, tuple[str, str]]:
    """Return {ma_tc: (uid, ky_thuat)} from black-box CSVs."""
    mapping: dict[str, tuple[str, str]] = {}
    for f in sorted((ROOT / "reports" / "blackbox" / "theo_lo" / "testcase").glob("*.csv")):
        with f.open(encoding="utf-8-sig", newline="") as fh:
            for r in csv.DictReader(fh):
                mapping[r["ma_tc"].strip()] = (r["uid"].strip(), r["ky_thuat"].strip())
    return mapping


def _eval_ids(expr: ast.AST) -> list[str]:
    val = eval(compile(ast.Expression(expr), "<ids>", "eval"), {})
    return [str(x) for x in val]


def _extract_node_source(lines: list[str], node: ast.AST) -> str:
    start = node.lineno
    decs = getattr(node, "decorator_list", [])
    if decs:
        start = min(start, *(d.lineno for d in decs))
    return "\n".join(lines[start - 1 : node.end_lineno])


def _is_test_func(node: ast.AST) -> bool:
    return isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith("test_")


def _build_preamble(src_path: Path, conftest_path: Path | None) -> str:
    text = src_path.read_text(encoding="utf-8")
    lines = text.splitlines()
    tree = ast.parse(text)

    preamble_parts: list[str] = []
    # Keep imports and module-level non-test definitions
    non_test_nodes = [n for n in tree.body if not _is_test_func(n)]

    # Separate import statements from helpers so conftest helpers sit cleanly after imports
    import_chunks: list[str] = []
    helper_chunks: list[str] = []
    seen_imports = True
    for node in non_test_nodes:
        chunk = _extract_node_source(lines, node)
        # Skip relative `from .conftest import ...` because we inline conftest.py
        if isinstance(node, ast.ImportFrom) and node.level > 0 and node.module == "conftest":
            continue
        if seen_imports and isinstance(node, (ast.Import, ast.ImportFrom)):
            import_chunks.append(chunk)
        else:
            seen_imports = False
            helper_chunks.append(chunk)

    conftest_imports: list[str] = []
    conftest_helpers: list[str] = []
    if conftest_path and conftest_path.is_file():
        ctext = conftest_path.read_text(encoding="utf-8")
        clines = ctext.splitlines()
        ctree = ast.parse(ctext)
        c_seen_imp = True
        for node in ctree.body:
            chunk = _extract_node_source(clines, node)
            if c_seen_imp and isinstance(node, (ast.Import, ast.ImportFrom)):
                conftest_imports.append(chunk)
            else:
                c_seen_imp = False
                conftest_helpers.append(chunk)

    merged_imports = import_chunks + [c for c in conftest_imports if c not in import_chunks]
    if merged_imports:
        preamble_parts.append("\n".join(merged_imports))
    if conftest_helpers:
        preamble_parts.append("\n\n".join(conftest_helpers))
    if helper_chunks:
        preamble_parts.append("\n\n".join(helper_chunks))
    return "\n\n\n".join(preamble_parts)


def _filter_parametrized_func(
    fn_node: ast.FunctionDef | ast.AsyncFunctionDef,
    lines: list[str],
    target_uid: str,
    target_techs: set[str],
    tc_map: dict[str, tuple[str, str]],
) -> str | None:
    """Return source for fn_node keeping only (target_uid, target_techs) items, or None."""
    decs = fn_node.decorator_list
    param_idx = None
    for i, d in enumerate(decs):
        if isinstance(d, ast.Call) and "parametrize" in ast.unparse(d.func):
            param_idx = i
            break

    if param_idx is None:
        m = TC_NAME_RE.search(fn_node.name)
        if not m:
            return None
        ma_tc = f"{m.group(1)}-BB-{m.group(2)}"
        uid, tech = tc_map.get(ma_tc, (m.group(1), ""))
        if uid == target_uid and tech in target_techs:
            return _extract_node_source(lines, fn_node)
        return None

    param_dec = decs[param_idx]
    argvalues_node = param_dec.args[1]
    assert isinstance(argvalues_node, (ast.List, ast.Tuple))
    ids_kw = next((k for k in param_dec.keywords if k.arg == "ids"), None)
    if ids_kw is not None:
        ids_list = _eval_ids(ids_kw.value)
    else:
        ids_list = []
        for elt in argvalues_node.elts:
            if isinstance(elt, ast.Call):
                id_kw = next((k for k in elt.keywords if k.arg == "id"), None)
                ids_list.append(ast.literal_eval(id_kw.value) if id_kw else "")
            else:
                ids_list.append("")
    if len(ids_list) != len(argvalues_node.elts):
        raise ValueError(f"Mismatch ids/argvalues in {fn_node.name}: {len(ids_list)} vs {len(argvalues_node.elts)}")

    kept_indices: list[int] = []
    for idx, tc_id in enumerate(ids_list):
        m = TC_NAME_RE.search(tc_id)
        if not m:
            continue
        ma_tc = f"{m.group(1)}-BB-{m.group(2)}"
        uid, tech = tc_map.get(ma_tc, (m.group(1), ""))
        if uid == target_uid and tech in target_techs:
            kept_indices.append(idx)

    if not kept_indices:
        return None
    if len(kept_indices) == len(ids_list):
        return _extract_node_source(lines, fn_node)

    # Rebuild the parametrize decorator cleanly while keeping original function body intact
    new_dec = copy.deepcopy(param_dec)
    new_elts = [copy.deepcopy(argvalues_node.elts[i]) for i in kept_indices]
    new_dec.args[1] = ast.List(elts=new_elts, ctx=ast.Load())
    new_ids = [ast.Constant(value=ids_list[i]) for i in kept_indices]
    for kw in new_dec.keywords:
        if kw.arg == "ids":
            kw.value = ast.List(elts=new_ids, ctx=ast.Load())
    ast.fix_missing_locations(new_dec)

    dec_lines: list[str] = []
    for i, d in enumerate(decs):
        if i == param_idx:
            dec_lines.append("@" + ast.unparse(new_dec))
        else:
            dec_lines.append("@" + "\n".join(lines[d.lineno - 1 : d.end_lineno]).lstrip("@"))
    body_src = "\n".join(lines[fn_node.lineno - 1 : fn_node.end_lineno])
    return "\n".join(dec_lines) + "\n" + body_src


def split_blackbox(units: list[wb_units.Unit], tc_map: dict[str, tuple[str, str]]) -> dict:
    # Map uid -> list of source bb test files containing its tests
    bb_files = sorted(BB_ROOT.rglob("test_*.py"))
    uid_to_files: dict[str, list[Path]] = defaultdict(list)
    parsed_cache: dict[Path, tuple[list[str], ast.Module, Path | None]] = {}

    for path in bb_files:
        text = path.read_text(encoding="utf-8")
        lines = text.splitlines()
        tree = ast.parse(text)
        conftest = path.parent / "conftest.py"
        parsed_cache[path] = (lines, tree, conftest if conftest.is_file() else None)
        found_uids = {m.group(1) for m in TC_RE.finditer(text)}
        for uid in found_uids:
            uid_to_files[uid].append(path)

    for out_dir, _ in OUT_SUITES.values():
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "__init__.py").write_text("", encoding="utf-8")

    counts = {k: 0 for k in OUT_SUITES}
    for unit in units:
        uid = unit.uid
        fname = unit_test_filename(uid, unit.name)
        src_paths = uid_to_files.get(uid, [])
        for tech_label, (out_dir, tech_set) in OUT_SUITES.items():
            file_blocks: list[str] = []
            for p_idx, src_path in enumerate(src_paths):
                lines, tree, conftest = parsed_cache[src_path]
                fn_blocks: list[str] = []
                for node in tree.body:
                    if _is_test_func(node):
                        src = _filter_parametrized_func(node, lines, uid, tech_set, tc_map)
                        if src:
                            fn_blocks.append(src)
                if fn_blocks:
                    if not file_blocks:
                        preamble = _build_preamble(src_path, conftest)
                        header = f"# {uid} ({unit.name}) — Bộ test {tech_label}\n"
                        file_blocks.append(header + preamble)
                    else:
                        # Rare case: unit spans >1 BB file; include second preamble cleanly
                        file_blocks.append(_build_preamble(src_path, conftest))
                    file_blocks.extend(fn_blocks)
            if file_blocks:
                (out_dir / fname).write_text(
                    "\n\n\n".join(file_blocks) + "\n", encoding="utf-8"
                )
                counts[tech_label] += 1
    return counts


def split_whitebox(units: list[wb_units.Unit]) -> int:
    wb_csv = ROOT / "reports" / "whitebox" / "BANG_TEST_CASE_HOP_TRANG_400.csv"
    uid_tests: dict[str, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))
    with wb_csv.open(encoding="utf-8-sig", newline="") as fh:
        for row in csv.DictReader(fh):
            uid = row["Mã unit"].strip()
            ft = row["File test"].strip()
            fn_name = row["Test"].strip().split("[", 1)[0]
            if fn_name not in uid_tests[uid][ft]:
                uid_tests[uid][ft].append(fn_name)

    OUT_C2.mkdir(parents=True, exist_ok=True)
    (OUT_C2 / "__init__.py").write_text("", encoding="utf-8")

    parsed_wb: dict[Path, tuple[list[str], ast.Module]] = {}
    written = 0
    for unit in units:
        uid = unit.uid
        fname = unit_test_filename(uid, unit.name)
        files_map = uid_tests.get(uid, {})
        blocks: list[str] = []
        for ft, fn_names in files_map.items():
            src_path = WB_ROOT / ft
            if src_path not in parsed_wb:
                text = src_path.read_text(encoding="utf-8")
                parsed_wb[src_path] = (text.splitlines(), ast.parse(text))
            lines, tree = parsed_wb[src_path]
            wanted = set(fn_names)
            fn_blocks = [
                _extract_node_source(lines, node)
                for node in tree.body
                if _is_test_func(node) and node.name in wanted
            ]
            if fn_blocks:
                if not blocks:
                    header = f"# {uid} ({unit.name}) — Bộ test Hộp trắng (C2)\n"
                    blocks.append(header + _build_preamble(src_path, None))
                else:
                    blocks.append(_build_preamble(src_path, None))
                blocks.extend(fn_blocks)
        if blocks:
            (OUT_C2 / fname).write_text("\n\n\n".join(blocks) + "\n", encoding="utf-8")
            written += 1
    return written


def main() -> int:
    if not BB_ROOT.is_dir() or not WB_ROOT.is_dir():
        print(
            "Bộ test đã được tách sẵn thành 3 thư mục "
            "(bo_test_phan_hoach, bo_test_bien, bo_test_c2). "
            "Script này chỉ dùng một lần khi tách từ cấu trúc cũ (commit 9842ed41e)."
        )
        return 0
    units = wb_units.load_units()
    tc_map = _load_bb_tech_map()
    bb_counts = split_blackbox(units, tc_map)
    wb_count = split_whitebox(units)
    print("Black-box unit files created:", bb_counts)
    print("White-box C2 unit files created:", wb_count)
    return 0


if __name__ == "__main__":
    sys.exit(main())
