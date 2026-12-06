"""Measure C2 branch coverage for unitv2 units from a coverage.py data file.

Usage:
    python tools/check_unitv2_c2.py .wb_cache/.coverage_v2 [--unit V2-001]

Outputs:
    reports/unitv2/c2_coverage_v2.json
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

from coverage.data import CoverageData

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tools" / "whitebox"))
from build_unitv2_dossiers import load_v2_units as _load_v2_pairs  # noqa: E402
from wb_cfg import EXIT, build, coverage_parser  # noqa: E402

UNITS_V2_DIR = ROOT / "units_v2"
OUT_JSON = ROOT / "reports" / "unitv2" / "c2_coverage_v2.json"


def load_v2_units():
    return [unit for _, unit in _load_v2_pairs()]


def build_measured_index(data: CoverageData, base_dir: Path) -> dict[str, list[tuple[int, int]]]:
    idx: dict[str, list[tuple[int, int]]] = {}
    for name in data.measured_files():
        candidate = Path(name)
        if not candidate.is_absolute():
            candidate = base_dir / candidate
        idx[str(candidate.resolve()).lower()] = data.arcs(name) or []
    return idx


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("data_file", help="Path to .coverage file (e.g. .wb_cache/.coverage_v2)")
    ap.add_argument("--unit", help="Check a single unit_id (e.g. V2-001)")
    ap.add_argument("--base-dir", default=str(ROOT / "kiemthu_tests"), help="Base dir for relative coverage paths")
    args = ap.parse_args()

    data_path = Path(args.data_file)
    if not data_path.is_absolute() and not data_path.exists():
        data_path = ROOT / data_path
    data = CoverageData(str(data_path))
    data.read()
    base_dir = Path(args.base_dir)

    units = load_v2_units()
    if args.unit:
        units = [u for u in units if u.uid == args.unit]
        if not units:
            print(f"Unit {args.unit} not found in {V2_CSV}")
            return 2

    measured_index = build_measured_index(data, base_dir)
    parser_cache = {}
    results = []
    total_arcs = 0
    total_covered = 0
    full_100 = 0
    measured_units = 0
    incomplete = []

    for unit in units:
        if unit.path not in parser_cache:
            parser_cache[unit.path] = coverage_parser(unit.path)
        parser = parser_cache[unit.path]
        cfg = build(unit)
        arcs = cfg["branch_arcs"]
        raw = measured_index.get(str(unit.path.resolve()).lower(), [])
        executed = {
            (a, EXIT if b < 0 else b)
            for a, b in parser.translate_arcs(raw)
        }
        covered = 0
        missing = []
        for arc in arcs:
            ok = (arc["from"], arc["to"]) in executed
            if ok:
                covered += 1
            else:
                missing.append(arc)
        pct = round(100.0 * covered / len(arcs), 1) if arcs else 100.0

        # Check if this unit has a C2 test file in Unit_v2/bo_test_c2
        has_c2_test = any((ROOT / "kiemthu_tests" / "Unit_v2" / "bo_test_c2").glob(f"test_{unit.uid.replace('-', '_')}_*.py"))
        if has_c2_test:
            measured_units += 1
            total_arcs += len(arcs)
            total_covered += covered
            if covered == len(arcs):
                full_100 += 1
            else:
                incomplete.append((unit.uid, unit.name, covered, len(arcs), missing))

        item = {
            "unit_id": unit.uid,
            "unit_name": unit.name,
            "source_file": unit.source_file,
            "has_c2_test": has_c2_test,
            "covered_arcs": covered,
            "total_arcs": len(arcs),
            "c2_pct": pct,
            "missing_arcs": missing,
        }
        results.append(item)

        if args.unit:
            print(f"\n{unit.uid} {unit.name} ({unit.source_file}:{unit.start}-{unit.end})")
            for arc in arcs:
                ok = (arc["from"], arc["to"]) in executed
                to = "thoát hàm" if arc["to"] == EXIT else f"L{arc['to']}"
                print(f"  [{'x' if ok else ' '}] L{arc['from']} -> {to} ({arc['label']})")
            print(f"C2 = {covered}/{len(arcs)} nhánh ({pct}%)")
            return 0 if covered == len(arcs) else 1

        # Update units_v2/<uid>/result.json if exists
        res_path = UNITS_V2_DIR / unit.uid / "result.json"
        if res_path.exists() and has_c2_test:
            rec = json.loads(res_path.read_text(encoding="utf-8"))
            rec["c2_measured_v2"] = {
                "covered_arcs": covered,
                "total_arcs": len(arcs),
                "c2_pct": pct,
            }
            res_path.write_text(json.dumps(rec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    summary = {
        "measured_units": measured_units,
        "full_100_units": full_100,
        "total_covered_arcs": total_covered,
        "total_arcs": total_arcs,
        "overall_c2_pct": round(100.0 * total_covered / total_arcs, 2) if total_arcs else 0.0,
        "incomplete_units": [
            {"unit_id": u, "unit_name": n, "covered": c, "total": t}
            for u, n, c, t, _ in incomplete
        ],
        "units": results,
    }
    OUT_JSON.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Measured C2 on {measured_units} Unit_v2 units: {full_100}/{measured_units} đạt 100% C2; {total_covered}/{total_arcs} nhánh ({summary['overall_c2_pct']}%)")
    if incomplete:
        print("Incomplete units:")
        for u, n, c, t, _ in incomplete[:15]:
            print(f"  - {u} {n}: {c}/{t}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
