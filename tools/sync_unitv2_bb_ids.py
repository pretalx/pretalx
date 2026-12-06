"""Sync all legacy Uxxx-BB-nn test case IDs to V2-xxx-BB-nn across:
  - units_v2/V2-xxx/bo_test_hop_den.md
  - units_v2/V2-xxx/bo_test_hop_den.csv
  - kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_xxx_*.py
  - units_v2/V2-xxx/dac_ta.md (header '### Uxxx' -> '### V2-xxx')

Reproducible script: running it again is a no-op (idempotent).
"""

from __future__ import annotations

import ast
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UNITS_V2 = ROOT / "units_v2"

LEGACY_ID_RE = re.compile(r"\bU\d{3}-BB-(\d+)\b")
LEGACY_FUNC_RE = re.compile(r"\btest_U\d{3}_BB_(\d+)\b")


def sync_unit(u_dir: Path) -> tuple[bool, int]:
    uid = u_dir.name  # e.g. V2-002
    uid_u = uid.replace("-", "_")  # e.g. V2_002
    ctx = json.loads((u_dir / "context.json").read_text(encoding="utf-8"))
    py_path = ROOT / ctx["v2_test_files"]["hop_den"]

    md_p = u_dir / "bo_test_hop_den.md"
    csv_p = u_dir / "bo_test_hop_den.csv"
    dac_ta_p = u_dir / "dac_ta.md"

    changed = False
    replaced_ids = 0

    # 1. Build sequential mapping for all test case IDs in bo_test_hop_den.csv -> V2-xxx-BB-01..NN
    with csv_p.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))

    hdr_idx = None
    for i, r in enumerate(rows):
        if "test case id" in ",".join(c.strip().lower() for c in r):
            hdr_idx = i
            break

    id_map: dict[str, str] = {}
    if hdr_idx is not None:
        has_legacy = any(
            LEGACY_ID_RE.search(r[0])
            for r in rows[hdr_idx + 1 :]
            if r and r[0].strip()
        )
        if has_legacy:
            seq = 0
            for r in rows[hdr_idx + 1 :]:
                if not any(c.strip() for c in r) or not r[0].strip() or r[0].strip().startswith(("=", "#")):
                    continue
                seq += 1
                old_id = r[0].strip()
                new_id = f"{uid}-BB-{seq:02d}"
                if old_id != new_id:
                    id_map[old_id] = new_id
                    r[0] = new_id
                    replaced_ids += 1
            if id_map:
                with csv_p.open("w", encoding="utf-8-sig", newline="") as f:
                    csv.writer(f).writerows(rows)
                changed = True

    # 2. Apply exact same ID mapping to bo_test_hop_den.md (single-pass regex to avoid chain collisions)
    md_txt = md_p.read_text(encoding="utf-8")
    new_md = md_txt
    if id_map:
        pat_md = re.compile(r"\b(?:" + "|".join(re.escape(k) for k in sorted(id_map, key=len, reverse=True)) + r")\b")
        new_md = pat_md.sub(lambda m: id_map[m.group(0)], new_md)
    new_md = LEGACY_ID_RE.sub(rf"{uid}-BB-\1", new_md)
    if new_md != md_txt:
        md_p.write_text(new_md, encoding="utf-8")
        changed = True

    # 3. Apply exact same ID mapping to pytest file (single-pass regex)
    py_txt = py_path.read_text(encoding="utf-8")
    new_py = py_txt
    if id_map:
        py_map: dict[str, str] = {}
        for old_id, new_id in id_map.items():
            py_map[f"test_{old_id.replace('-', '_')}"] = f"test_{new_id.replace('-', '_')}"
            py_map[old_id] = new_id
        pat_py = re.compile(r"\b(?:" + "|".join(re.escape(k) for k in sorted(py_map, key=len, reverse=True)) + r")\b")
        new_py = pat_py.sub(lambda m: py_map[m.group(0)], new_py)
    new_py = LEGACY_FUNC_RE.sub(rf"test_{uid_u}_BB_\1", new_py)
    new_py = LEGACY_ID_RE.sub(rf"{uid}-BB-\1", new_py)

    if new_py != py_txt:
        ast.parse(new_py)  # verify syntax
        py_path.write_text(new_py, encoding="utf-8")
        changed = True

    # 4. Also normalize dac_ta.md title line '### Uxxx' -> '### V2-xxx'
    if dac_ta_p.is_file():
        dt_txt = dac_ta_p.read_text(encoding="utf-8")
        new_dt = re.sub(r"^###\s+U\d{3}\b", f"### {uid}", dt_txt, count=1)
        if new_dt != dt_txt:
            dac_ta_p.write_text(new_dt, encoding="utf-8")
            changed = True

    return changed, replaced_ids


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    before_md = sum(
        1
        for p in UNITS_V2.glob("V2-*/bo_test_hop_den.md")
        if LEGACY_ID_RE.search(p.read_text(encoding="utf-8"))
    )
    updated_units = 0
    total_ids = 0
    for u_dir in sorted(UNITS_V2.glob("V2-*")):
        ch, cnt = sync_unit(u_dir)
        if ch:
            updated_units += 1
            total_ids += cnt

    after_md = sum(
        1
        for p in UNITS_V2.glob("V2-*/bo_test_hop_den.md")
        if LEGACY_ID_RE.search(p.read_text(encoding="utf-8"))
    )
    after_csv = sum(
        1
        for p in UNITS_V2.glob("V2-*/bo_test_hop_den.csv")
        if LEGACY_ID_RE.search(p.read_text(encoding="utf-8"))
    )
    after_py = sum(
        1
        for p in (ROOT / "kiemthu_tests" / "Unit_v2" / "bo_test_hop_den").glob("test_V2_*.py")
        if LEGACY_ID_RE.search(p.read_text(encoding="utf-8")) or LEGACY_FUNC_RE.search(p.read_text(encoding="utf-8"))
    )
    print(f"bo_test_hop_den.md with legacy Uxxx-BB-nn before: {before_md}")
    print(f"Units synced: {updated_units} ({total_ids} test case IDs remapped)")
    print(f"Remaining legacy Uxxx-BB-nn — MD: {after_md} | CSV: {after_csv} | PY: {after_py}")
    return 0 if (after_md == 0 and after_csv == 0 and after_py == 0) else 1


if __name__ == "__main__":
    sys.exit(main())
