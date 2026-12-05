"""Print the C2 branch coverage of one unit from a coverage data file.

Usage: python tools/whitebox/wb_check_unit.py U038 path/to/.coverage

Used by ``reports/whitebox/units/<unit>/chay_test.ps1``.  Branch arcs come
from the unit's CFG (wb_cfg.build), measured arcs are normalised with
coverage.py's own ``translate_arcs`` exactly like ``coverage report``.
"""

import sys
from pathlib import Path

from coverage.data import CoverageData

from wb_cfg import EXIT, build, coverage_parser
from wb_units import load_units


def measured_arcs(data, path):
    target = str(path.resolve()).lower()
    for name in data.measured_files():
        candidate = Path(name)
        if not candidate.is_absolute():
            candidate = (Path.cwd() / candidate)
        if str(candidate.resolve()).lower() == target:
            return data.arcs(name) or []
    return []


def main(uid, data_file):
    sys.stdout.reconfigure(encoding="utf-8")
    unit = next(u for u in load_units() if u.uid == uid)
    cfg = build(unit)
    data = CoverageData(data_file)
    data.read()
    parser = coverage_parser(unit.path)
    executed = {
        (a, EXIT if b < 0 else b)
        for a, b in parser.translate_arcs(measured_arcs(data, unit.path))
    }
    arcs = cfg["branch_arcs"]
    print(f"\n{unit.uid} {unit.name}  ({unit.source_file}:{unit.def_line}-{unit.end})")
    if not arcs:
        print("C2 = N/A: coverage.py không ghi nhận nhánh nào trong unit này "
              "(xem bảng điều kiện trong README.md).")
        return 0
    covered = 0
    for arc in arcs:
        ok = (arc["from"], arc["to"]) in executed
        covered += ok
        to = "thoát hàm" if arc["to"] == EXIT else f"L{arc['to']}"
        print(f"  [{'x' if ok else ' '}] L{arc['from']} -> {to} ({arc['label']})")
    print(f"C2 = {covered}/{len(arcs)} nhánh ({100 * covered / len(arcs):.1f}%)")
    return 0 if covered == len(arcs) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
