"""Enforce black-box input-only partition labels and 2-decimal float boundary rules.

1. Updates float boundary cases in ``U367`` (``2.24``/``2.25``/``2.26``, step 0.01)
   and ``U342`` (``0.03``/``0.04`` around ``0.03928``, step 0.01).
2. Normalizes ``bien_dau_vao`` in ``reports/blackbox/theo_lo/phan_hoach/*.csv``
   so no partition row is labeled as a bare local variable declared inside the
   function body — every row explicitly references the unit's input parameter(s)
   or ``self``/``request`` input state.
"""

from __future__ import annotations

import ast
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "whitebox"))

import wb_units  # noqa: E402


def update_csv(path: Path, fn) -> int:
    with path.open(encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        fields = list(reader.fieldnames or [])
        rows = list(reader)
    changed = 0
    for row in rows:
        if fn(row):
            changed += 1
    if changed:
        with path.open("w", encoding="utf-8-sig", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)
    return changed


def fix_u367_tc(row: dict) -> bool:
    if row["ma_tc"] == "U367-BB-04":
        row["dau_vao"] = "_raw_score(0.00)"
        return True
    if row["ma_tc"] == "U367-BB-06":
        row["lop_hoac_bien"] = "value: 2.24 (cận biên dưới, bước -0.01)"
        row["dau_vao"] = "_raw_score(2.24)"
        return True
    if row["ma_tc"] == "U367-BB-07":
        row["lop_hoac_bien"] = "value: 2.26 (cận biên trên, bước +0.01)"
        row["dau_vao"] = "_raw_score(2.26)"
        return True
    return False


def fix_u367_ph(row: dict) -> bool:
    if row["uid"] == "U367":
        new_val = (
            row["gia_tri_bien_chon"]
            .replace("2.249", "2.24")
            .replace("2.251", "2.26")
        )
        if new_val != row["gia_tri_bien_chon"]:
            row["gia_tri_bien_chon"] = new_val
            return True
    return False


def fix_u342_tc(row: dict) -> bool:
    if row["ma_tc"] == "U342-BB-07":
        row["lop_hoac_bien"] = (
            "c (0.00..1.00): cận biên dưới ngưỡng = 0.03 (2 chữ số, bước 0.01)"
        )
        row["dau_vao"] = "c=0.03"
        row["ket_qua_mong_doi"] = "≈ 0.0023220 (nhánh c <= 0.03928)"
        return True
    if row["ma_tc"] == "U342-BB-08":
        row["lop_hoac_bien"] = (
            "c (0.00..1.00): cận biên trên ngưỡng = 0.04 (2 chữ số, bước 0.01)"
        )
        row["dau_vao"] = "c=0.04"
        row["ket_qua_mong_doi"] = "≈ 0.0030955 (nhánh c > 0.03928)"
        return True
    return False


def fix_u342_ph(row: dict) -> bool:
    if row["uid"] == "U342":
        new_val = (
            row["gia_tri_bien_chon"]
            .replace("0.03927", "0.03")
            .replace("0.03929", "0.04")
        )
        if new_val != row["gia_tri_bien_chon"]:
            row["gia_tri_bien_chon"] = new_val
            return True
    return False


EXPLICIT_REMAP = {
    "U002": {
        "delta = event.date_from - source.date_from": "event.date_from & source.date_from (chênh lệch ngày)",
    },
    "U038": {
        "deadline (type.deadline hoặc cfp.deadline) so với now": "self.submission_type.deadline / self.event.cfp.deadline (so với now)",
        "access_code (draft)": "self.access_code (khi self.state=DRAFT)",
    },
    "U039": {
        "height_after_title": "talk & col_width (độ dài title so với chiều cao ô)",
    },
    "U057": {
        "diff = len(old_filtered) - len(new_filtered)": "old_slots & new_slots (chênh lệch số slot hợp lệ)",
    },
    "U226": {
        "ordering (kết quả super().get_ordering từ ?ordering= / view.ordering)": "request.GET['ordering'] / view.ordering",
    },
}


def main() -> int:
    units = {u.uid: u for u in wb_units.load_units()}
    c1 = update_csv(ROOT / "reports/blackbox/theo_lo/testcase/orga_b.csv", fix_u367_tc)
    c2 = update_csv(ROOT / "reports/blackbox/theo_lo/phan_hoach/orga_b.csv", fix_u367_ph)
    c3 = update_csv(ROOT / "reports/blackbox/theo_lo/testcase/common_misc.csv", fix_u342_tc)
    c4 = update_csv(ROOT / "reports/blackbox/theo_lo/phan_hoach/common_misc.csv", fix_u342_ph)
    print(f"Updated float boundary CSV rows: {c1 + c2 + c3 + c4}")

    normalized = 0
    for f in sorted((ROOT / "reports/blackbox/theo_lo/phan_hoach").glob("*.csv")):
        def norm_row(row: dict) -> bool:
            uid = row["uid"].strip()
            v = row["bien_dau_vao"].strip()
            if uid in EXPLICIT_REMAP and v in EXPLICIT_REMAP[uid]:
                row["bien_dau_vao"] = EXPLICIT_REMAP[uid][v]
                return True
            u = units[uid]
            fn = u.node
            params = [
                a.arg for a in fn.args.posonlyargs + fn.args.args + fn.args.kwonlyargs
            ]
            param_set = set(params)
            if fn.args.vararg:
                param_set.add(fn.args.vararg.arg)
            if fn.args.kwarg:
                param_set.add(fn.args.kwarg.arg)
            locals_assigned = set()
            for node in ast.walk(fn):
                if isinstance(node, ast.Assign):
                    for t in node.targets:
                        if isinstance(t, ast.Name):
                            locals_assigned.add(t.id)
                elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
                    locals_assigned.add(node.target.id)
            pure_locals = locals_assigned - param_set
            tok = re.split(r"[\s(=.,&/]+", v)[0]
            if tok in pure_locals and not v.startswith(("self.", "request.", "Input [")):
                input_anchor = ", ".join(p for p in params if p not in ("args", "kwargs")) or "self"
                row["bien_dau_vao"] = f"Input [{input_anchor}] → {v}"
                return True
            return False

        normalized += update_csv(f, norm_row)
    print(f"Normalized local-variable partition labels: {normalized}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
