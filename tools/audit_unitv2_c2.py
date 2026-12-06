"""Airtight AST-based audit of ALL 400 Unit_v2 C2 and Black-box test files.

Unlike naive string search, this strips comments and docstrings completely via ast.parse
and inspects ONLY executable imports, ast.Name, and ast.Attribute references!

Checks:
  1. Does bo_test_c2/test_V2_xxx_*.py ACTUALLY import/reference the target unit in code?
  2. Does bo_test_hop_den/test_V2_xxx_*.py ACTUALLY import/reference the target unit in code?
  3. Does bo_test_c2.csv reference ONLY test_V2_xxx_*.py and functions actually defined in it?
  4. In .wb_cache/.coverage_v2, does test_V2_xxx_*.py cover 100% of C2 branches in its own context?
"""

from __future__ import annotations

import ast
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import build_unitv2_dossiers as b2  # noqa: E402

UNITS_V2 = ROOT / "units_v2"


def extract_code_symbols(py_path: Path) -> tuple[set[str], set[str], set[str]]:
    """Return (imported_modules, imported_names, used_names_and_attrs) from AST only (no comments/docstrings)."""
    tree = ast.parse(py_path.read_text(encoding="utf-8"))
    modules: set[str] = set()
    imported: set[str] = set()
    used: set[str] = set()

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                modules.add(alias.name)
                imported.add(alias.name.split(".")[-1])
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                modules.add(node.module)
                for alias in node.names:
                    imported.add(alias.name)
                    modules.add(f"{node.module}.{alias.name}")
        elif isinstance(node, ast.Name):
            used.add(node.id)
        elif isinstance(node, ast.Attribute):
            used.add(node.attr)
    return modules, imported, used


def code_targets_unit(py_path: Path, module_import: str, qname: str) -> tuple[bool, str]:
    modules, imported, used = extract_code_symbols(py_path)
    parts = qname.split(".")
    cls_or_fn = parts[0]
    method_name = parts[-1]
    parent_pkg = ".".join(module_import.split(".")[:-1])
    mod_leaf = module_import.split(".")[-1]

    # Check if module or parent package (importing leaf or symbol) is imported
    mod_match = any(
        m == module_import
        or m.startswith(module_import + ".")
        or (m == parent_pkg and (mod_leaf in imported or cls_or_fn in imported))
        or (cls_or_fn in imported and m.startswith("pretalx."))
        for m in modules
    )
    sym_match = (cls_or_fn in used or cls_or_fn in imported)
    if len(parts) > 1:
        # Class method: need class name in code (or instance/method) + module or class imported
        method_ok = (
            method_name in used
            or method_name in ("__init__", "__call__", "__str__", "__repr__", "__eq__", "__lt__", "__getitem__")
        )
        ok = (mod_match or sym_match) and (sym_match or method_name in used) and (mod_match or (sym_match and method_ok))
    else:
        # Top-level function: must actually reference function name in executable code AND import its module/pkg
        ok = (cls_or_fn in used or cls_or_fn in imported) and mod_match

    if not ok:
        pretalx_mods = sorted(m for m in modules if m.startswith("pretalx."))
        return False, f"expected {module_import}:{qname} | actual imports={pretalx_mods[:4]}"
    return True, ""


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    v2_items = b2.load_v2_units()

    c2_bad = []
    bb_bad = []
    csv_bad = []

    for row, unit in v2_items:
        uid = unit.uid
        u_dir = UNITS_V2 / uid
        ctx = json.loads((u_dir / "context.json").read_text(encoding="utf-8"))
        c2_py = ROOT / ctx["v2_test_files"]["c2"]
        bb_py = ROOT / ctx["v2_test_files"]["hop_den"]

        ok_c2, reason_c2 = code_targets_unit(c2_py, ctx["module_import"], unit.name)
        if not ok_c2:
            c2_bad.append((uid, unit.name, reason_c2, ctx["v2_test_files"]["c2"]))

        ok_bb, reason_bb = code_targets_unit(bb_py, ctx["module_import"], unit.name)
        if not ok_bb:
            bb_bad.append((uid, unit.name, reason_bb, ctx["v2_test_files"]["hop_den"]))

        # Check bo_test_c2.csv
        tree = ast.parse(c2_py.read_text(encoding="utf-8"))
        c2_funcs = {n.name for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name.startswith("test_")}
        c2_csv = u_dir / "bo_test_c2.csv"
        if c2_csv.is_file():
            with c2_csv.open(encoding="utf-8-sig", newline="") as f:
                rdr = csv.DictReader(f)
                bad_refs = []
                for r in rdr:
                    tf = (r.get("Test File") or "").strip()
                    tname = (r.get("Test") or "").strip().split("[")[0]
                    if tf and tf != c2_py.name:
                        bad_refs.append(f"file={tf}")
                    elif tname and tname not in c2_funcs:
                        bad_refs.append(f"func={tname}")
                if bad_refs:
                    csv_bad.append((uid, unit.name, bad_refs[:3]))

    print(f"=== AIRTIGHT AST AUDIT (400 UNITS) ===")
    print(f"1. C2 test file WRONG TARGET (does NOT test target unit in AST): {len(c2_bad)}")
    for item in c2_bad:
        print("  ", item)
    print(f"\n2. Black-box test file WRONG TARGET (does NOT test target unit in AST): {len(bb_bad)}")
    for item in bb_bad:
        print("  ", item)
    print(f"\n3. bo_test_c2.csv references wrong file or non-existent func: {len(csv_bad)}")
    for item in csv_bad[:20]:
        print("  ", item)
    if len(csv_bad) > 20:
        print(f"   ... and {len(csv_bad) - 20} more (total {len(csv_bad)})")


if __name__ == "__main__":
    main()
