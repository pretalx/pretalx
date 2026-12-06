"""Verify all 5 fixes across all 400 Unit_v2 units:
  1. Every adjacent node pair in bo_test_c2.md paths is a real edge in cfg.txt (0 violations)
  2. Every statement-level if/for/while in cfg.txt has >= 2 outgoing edges (0 violations) & C2 branches == 2068
  3. Zero generic 'Thực thi thành công nhánh đích' in bo_test_c2.md & exact 1-to-1 row count vs junit_c2.xml
  4. Zero 'CC <n>' in dac_ta.md headers
  5. Zero files using django_db or db fixture in Unit_v2/bo_test_hop_den/
"""

from __future__ import annotations

import ast
import re
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tools" / "whitebox"))
import build_unitv2_dossiers as b2  # noqa: E402
import wb_cfg  # noqa: E402

UNITS_V2 = ROOT / "units_v2"
BB_DIR = ROOT / "kiemthu_tests" / "Unit_v2" / "bo_test_hop_den"
JUNIT_C2 = ROOT / "reports" / "unitv2" / "minh_chung" / "junit_c2.xml"


def parse_cfg_txt_edges(cfg_path: Path) -> set[tuple[str, str]]:
    edges: set[tuple[str, str]] = set()
    for ln in cfg_path.read_text(encoding="utf-8").splitlines():
        s = ln.strip()
        if s.startswith("START → "):
            edges.add(("START", s.split("START → ", 1)[1].strip()))
            continue
        m = re.match(r"^(\d+)\s+L\d+", s)
        if m:
            u = m.group(1)
            for tgt in re.findall(r"→\s*(\d+|EXIT)", s):
                edges.add((u, tgt))
    return edges


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")

    # Load JUnit C2 counts per unit
    c2_counts: dict[str, int] = defaultdict(int)
    for tc in ET.parse(str(JUNIT_C2)).getroot().iter("testcase"):
        m = re.search(r"test_(V2_\d{3})_", tc.attrib.get("classname", ""))
        if m:
            c2_counts[m.group(1).replace("_", "-")] += 1

    # Check 1, 2, 3, 4
    v1_bad_edges = []
    v1_total_paths = 0
    v2_missing_dec = []
    v2_total_branches = 0
    v3_generic_eo = []
    v3_row_mismatch = []
    v4_cc_left = []

    for _, unit in b2.load_v2_units():
        uid = unit.uid
        u_dir = UNITS_V2 / uid

        # Check 2: CFG decision nodes & branch count
        cfg = wb_cfg.build(unit)
        v2_total_branches += len(cfg["branch_arcs"])
        stmts = wb_cfg.statement_nodes(unit)
        out_e: dict[str, list[dict]] = {}
        for e in cfg["edges"]:
            out_e.setdefault(e["from"], []).append(e)
        for blk in cfg["blocks"]:
            bid = blk["id"]
            if bid in ("START", "EXIT"):
                continue
            decs = [ln for ln in blk["lines"] if isinstance(stmts.get(ln), (ast.If, ast.For, ast.AsyncFor, ast.While))]
            if decs and len(out_e.get(bid, [])) < 2:
                v2_missing_dec.append((uid, bid, decs))

        # Check 1 & 3: bo_test_c2.md paths vs cfg.txt edges, EO, row counts
        cfg_edges = parse_cfg_txt_edges(u_dir / "cfg.txt")
        md_txt = (u_dir / "bo_test_c2.md").read_text(encoding="utf-8")
        if "Thực thi thành công nhánh đích" in md_txt:
            v3_generic_eo.append(uid)

        sec1 = md_txt.split("## 1.", 1)[1].split("## 2.", 1)[0]
        for ln in sec1.splitlines():
            if not ln.startswith("| P"):
                continue
            cols = [c.strip() for c in ln.strip().strip("|").split("|")]
            if len(cols) >= 3:
                raw_paths = cols[2].strip("`")
                for seg in raw_paths.split(" ; "):
                    nodes = [x.strip() for x in seg.split("→") if x.strip()]
                    v1_total_paths += 1
                    for i in range(len(nodes) - 1):
                        if (nodes[i], nodes[i + 1]) not in cfg_edges:
                            v1_bad_edges.append((uid, cols[1], nodes[i], nodes[i + 1]))

        sec2 = md_txt.split("## 2.", 1)[1]
        tb_rows = [ln for ln in sec2.splitlines() if ln.startswith(f"| {uid}-WB-")]
        if len(tb_rows) != c2_counts[uid]:
            v3_row_mismatch.append((uid, len(tb_rows), c2_counts[uid]))

        # Check 4: dac_ta.md header CC -> V(G)
        dt_hdr = "\n".join((u_dir / "dac_ta.md").read_text(encoding="utf-8").splitlines()[:5])
        if re.search(r"\bCC\s+\d+\b", dt_hdr):
            v4_cc_left.append(uid)

    # Check 5: django_db / db fixture in bo_test_hop_den
    v5_django_db = []
    v5_db_fixture = []
    for p in sorted(BB_DIR.glob("test_V2_*.py")):
        t = p.read_text(encoding="utf-8")
        if "django_db" in t:
            v5_django_db.append(p.name)
        if re.search(r"def\s+\w+\([^)]*\bdb\b", t):
            v5_db_fixture.append(p.name)

    print("=== VERIFICATION OF ALL 5 TASKS (400 UNITS) ===")
    print(f"1. CFG path edge violations ({v1_total_paths} paths) : {len(v1_bad_edges)} (expected: 0)")
    print(f"2. CFG decision nodes <2 edges / C2 branches : {len(v2_missing_dec)} violations | {v2_total_branches} branches (expected: 0 | 2068)")
    print(f"3. Generic EO / Row count mismatches         : {len(v3_generic_eo)} generic | {len(v3_row_mismatch)} mismatches (expected: 0 | 0)")
    print(f"4. dac_ta.md headers still containing 'CC n' : {len(v4_cc_left)} (expected: 0)")
    print(f"5. bo_test_hop_den using django_db / db fix  : {len(v5_django_db)} django_db | {len(v5_db_fixture)} db fixture (expected: 0 | 0)")

    ok = (
        not v1_bad_edges
        and not v2_missing_dec
        and v2_total_branches == 2068
        and not v3_generic_eo
        and not v3_row_mismatch
        and not v4_cc_left
        and not v5_django_db
        and not v5_db_fixture
    )
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
