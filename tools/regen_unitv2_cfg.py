"""Regenerate units_v2/V2-xxx/cfg.txt for all 400 units using the fixed
tools/whitebox/wb_cfg.py, and verify:
  1. Every statement-level decision node (if/for/while) has >= 2 outgoing edges (0 violations)
  2. Total C2 branches across all 400 units == 2068
"""

from __future__ import annotations

import ast
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tools" / "whitebox"))
import build_unitv2_dossiers as b2  # noqa: E402
import extract_unit_context as ctx_mod  # noqa: E402
import wb_cfg  # noqa: E402

UNITS_V2_DIR = ROOT / "units_v2"


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    v2_items = b2.load_v2_units()

    total_branches = 0
    violations = []
    changed = 0

    for _, unit in v2_items:
        cfg = wb_cfg.build(unit)
        total_branches += len(cfg["branch_arcs"])

        # Verify every decision block has >= 2 outgoing edges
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
                violations.append((unit.uid, bid, decs, out_e.get(bid, [])))

        cfg_txt = ctx_mod.format_cfg_text(cfg, unit) + "\n"
        out_p = UNITS_V2_DIR / unit.uid / "cfg.txt"
        old_txt = out_p.read_text(encoding="utf-8") if out_p.is_file() else ""
        if cfg_txt != old_txt:
            out_p.write_text(cfg_txt, encoding="utf-8")
            changed += 1

    print(f"Regenerated cfg.txt for 400 units ({changed} files updated).")
    print(f"Total C2 branches: {total_branches} (expected: 2068)")
    print(f"Decision nodes with < 2 outgoing edges: {len(violations)}")
    for v in violations:
        print("  VIOLATION:", v)
    return 0 if (total_branches == 2068 and not violations) else 1


if __name__ == "__main__":
    sys.exit(main())
