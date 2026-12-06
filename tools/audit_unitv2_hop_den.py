"""Strict audit of all 400 units_v2/V2-xxx/bo_test_hop_den.{md,csv} and
kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_xxx_*.py.

Checks:
  A. Compound/merged variable names in BVA or ECT tables (e.g. 'a & b', 'a, b')
  B. Generic/vague nom values instead of concrete values
  C. Incomplete Robust BVA (< 3 points for B >= 1, or missing B-1 / B+1)
  D. Wrong type/step or non-numeric variable in BVA table
  E. Mismatch between CSV test cases and pytest test count/cases
  F. Jargon / formatting defects (double backticks, 'Theo điều kiện đầu vào hợp lệ', etc.)
"""

from __future__ import annotations

import ast
import csv
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UNITS_V2 = ROOT / "units_v2"
TESTS_V2 = ROOT / "kiemthu_tests" / "Unit_v2" / "bo_test_hop_den"

GENERIC_NOM_PATTERNS = [
    "mức bình thường",
    "giá trị giữa miền",
    "giá trị nguyên giữa",
    "chuỗi hợp lệ giữa",
    "kích thước giữa",
    "mốc ngày giữa",
    "mốc thời gian giữa",
    "xem điều kiện nền",
    "xem precondition",
    "norm (mặc định",
]


def parse_csv(path: Path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    bva_rows, ect_rows, tc_rows = [], [], []
    sec = None
    for r in rows:
        if not any(c.strip() for c in r):
            continue
        f0 = r[0].strip()
        if f0.startswith("==="):
            if "MUC 1" in f0:
                sec = "bva_hdr"
            elif "MUC 2" in f0:
                sec = "ect_hdr"
            elif "MUC 3" in f0:
                sec = "tc_hdr"
            continue
        if sec == "bva_hdr":
            sec = "bva"
            continue
        if sec == "ect_hdr":
            sec = "ect"
            continue
        if sec == "tc_hdr":
            sec = "tc"
            continue
        if sec == "bva":
            if "không có biến mang biên số" not in f0.lower():
                bva_rows.append(r)
        elif sec == "ect":
            ect_rows.append(r)
        elif sec == "tc":
            tc_rows.append(r)
    return bva_rows, ect_rows, tc_rows


def count_pytest_funcs(py_path: Path) -> int:
    tree = ast.parse(py_path.read_text(encoding="utf-8"))
    cnt = 0
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith("test_"):
            # check parametrize
            param_n = 1
            for dec in node.decorator_list:
                if isinstance(dec, ast.Call) and "parametrize" in ast.unparse(dec.func):
                    if len(dec.args) >= 2 and isinstance(dec.args[1], (ast.List, ast.Tuple)):
                        param_n *= len(dec.args[1].elts)
            cnt += param_n
    return cnt


def audit_all() -> tuple[dict[str, list[str]], Counter, dict[str, list[str]], list[str]]:
    counts = Counter()
    examples: dict[str, list[str]] = {}
    per_unit: dict[str, list[str]] = {}
    units_with_bva: list[str] = []

    def record(code: str, uid: str, detail: str):
        counts[code] += 1
        per_unit.setdefault(uid, []).append(f"{code}: {detail}")
        examples.setdefault(code, [])
        if len(examples[code]) < 8:
            examples[code].append(f"{uid}: {detail}")

    for u_dir in sorted(UNITS_V2.glob("V2-*")):
        uid = u_dir.name
        csv_p = u_dir / "bo_test_hop_den.csv"
        bva_rows, ect_rows, tc_rows = parse_csv(csv_p)
        ctx = json.loads((u_dir / "context.json").read_text(encoding="utf-8"))
        py_p = ROOT / ctx["v2_test_files"]["hop_den"]

        if bva_rows:
            units_with_bva.append(uid)

        for r in bva_rows:
            var = r[0]
            if any(tok in var for tok in (" & ", " và ", ", ", " / ")):
                record("A_compound_bva_var", uid, var)
            nom = (r[2] if len(r) > 2 else "").lower()
            if not nom or nom in ("-", "—") or any(p in nom for p in GENERIC_NOM_PATTERNS):
                record("B_generic_nom", uid, f"{var} -> nom='{r[2] if len(r) > 2 else ''}'")
            btxt = r[3] if len(r) > 3 else ""
            nums = re.findall(r"-?\d+(?:\.\d+)?", btxt)
            if len(nums) == 2 and "0" not in nums:
                record("C_1sided_bva_doc", uid, f"{var} -> bounds='{btxt}'")
            tstep = (r[1] if len(r) > 1 else "").lower()
            if "bật/tắt" in tstep or "bool" in tstep:
                record("D_bool_in_bva", uid, f"{var} -> type='{r[1]}'")
            if "độ dài chuỗi" in tstep and any(
                k in var.lower()
                for k in ("options", "list", "số lượng", "số phần tử", "số ngôn ngữ", "số dòng", "số loại", "count", "items", "tags", "locales", "types")
            ):
                record("D_wrong_type_step", uid, f"{var} -> type='{r[1]}'")

        for r in ect_rows:
            var = r[0]
            if " & " in var:
                record("A_compound_ect_var", uid, var)
            if len(r) > 1 and "theo điều kiện đầu vào hợp lệ" in r[1].lower():
                record("F_placeholder_valid", uid, f"{var} -> valid='{r[1]}'")

        bva_tcs = [t for t in tc_rows if "biên" in (t[1] if len(t) > 1 else "").lower()]
        if bva_rows and not bva_tcs:
            record("E_bva_var_but_no_bva_tc", uid, f"{len(bva_rows)} bva vars, 0 bva TCs")
        if bva_tcs and not bva_rows:
            record("E_bva_tc_but_no_bva_var", uid, f"0 bva vars, {len(bva_tcs)} bva TCs")

        py_cnt = count_pytest_funcs(py_p)
        if py_cnt != len(tc_rows):
            record("E_tc_vs_pytest_count", uid, f"csv={len(tc_rows)} vs pytest={py_cnt}")

        # Check duplicate test function names in pytest file
        tree = ast.parse(py_p.read_text(encoding="utf-8"))
        fn_names = [n.name for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name.startswith("test_")]
        if len(fn_names) != len(set(fn_names)):
            record("G_duplicate_pytest_def", uid, f"{py_p.name} has duplicate def test_*")

        # Check MD has all 3 sections and matches CSV test case count
        md_p = u_dir / "bo_test_hop_den.md"
        if not md_p.is_file():
            record("H_md_missing", uid, "bo_test_hop_den.md missing")
        else:
            md_txt = md_p.read_text(encoding="utf-8")
            if "## 1." not in md_txt or "## 2." not in md_txt or "## 3." not in md_txt:
                record("H_md_missing_sections", uid, "missing ## 1./2./3.")
            m3 = md_txt.split("## 3.", 1)[-1]
            md_tc_rows = [
                ln for ln in m3.splitlines()
                if ln.strip().startswith("|") and not ln.strip().startswith("|---") and "Test Case ID" not in ln and "Mã TC" not in ln
            ]
            if len(md_tc_rows) != len(tc_rows):
                record("H_md_vs_csv_count", uid, f"md={len(md_tc_rows)} vs csv={len(tc_rows)}")

    return per_unit, counts, examples, units_with_bva


def main() -> None:
    import sys

    per_unit, counts, examples, units_with_bva = audit_all()
    if len(sys.argv) >= 3 and sys.argv[1] == "--dump-json":
        out_p = Path(sys.argv[2])
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(json.dumps(per_unit, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Total units: 400 | Units with BVA vars: {len(units_with_bva)} | Units with >=1 defect: {len(per_unit)}")
    print("\nDefect breakdown:")
    for k, v in counts.most_common():
        print(f"  {k}: {v}")
        for ex in examples[k]:
            print(f"    - {ex}")


if __name__ == "__main__":
    main()
