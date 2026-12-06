"""Fix Task 4: Replace 'CC <n>' in units_v2/V2-xxx/dac_ta.md headers with
'V(G) <vg>' taken from reports/unitv2/unitv2_400.csv, and verify 0 remaining 'CC <n>'.
"""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UNITS_V2_DIR = ROOT / "units_v2"
V2_CSV = ROOT / "reports" / "unitv2" / "unitv2_400.csv"


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    vg_map: dict[str, str] = {}
    with V2_CSV.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            uid = (row.get("unit_id") or row.get("v2_uid") or row.get("uid") or "").strip()
            vg = (row.get("V(G)") or row.get("vg") or "").strip()
            if uid and vg:
                vg_map[uid] = vg

    assert len(vg_map) == 400, f"Expected 400 units in {V2_CSV}, got {len(vg_map)}"

    cc_re = re.compile(r"\bCC\s+\d+\b")
    vg_re = re.compile(r"\bV\(G\)\s+\d+\b")
    before_cc = 0
    updated = 0
    after_cc = 0

    for uid, vg in sorted(vg_map.items()):
        p = UNITS_V2_DIR / uid / "dac_ta.md"
        txt = p.read_text(encoding="utf-8")
        lines = txt.splitlines(keepends=True)
        # Check first 5 header lines
        had_cc = any(cc_re.search(ln) for ln in lines[:5])
        if had_cc:
            before_cc += 1
        changed = False
        for i in range(min(5, len(lines))):
            if cc_re.search(lines[i]):
                lines[i] = cc_re.sub(f"V(G) {vg}", lines[i])
                changed = True
            elif vg_re.search(lines[i]):
                new_ln = vg_re.sub(f"V(G) {vg}", lines[i])
                if new_ln != lines[i]:
                    lines[i] = new_ln
                    changed = True
        if changed:
            p.write_text("".join(lines), encoding="utf-8")
            updated += 1
        final_lines = p.read_text(encoding="utf-8").splitlines()[:5]
        if any(cc_re.search(ln) for ln in final_lines):
            after_cc += 1

    print(f"dac_ta.md headers with 'CC n' before: {before_cc}/400")
    print(f"Files updated to 'V(G) n': {updated}")
    print(f"dac_ta.md headers with 'CC n' after : {after_cc}/400")
    return 0 if after_cc == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
