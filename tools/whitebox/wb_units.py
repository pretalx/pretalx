"""Locate the 400 sampled units in the current source tree.

The line numbers in ``reports/unit_branch_sample_400.csv`` come from an older
Radon run, so units are located again by qualified name with ``ast``.  When a
name occurs more than once in a file (e.g. a property getter and setter), the
definition closest to the CSV line is chosen.
"""

import ast
import csv
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CSV_PATH = ROOT / "reports" / "unit_branch_sample_400.csv"


@dataclass
class Unit:
    uid: str  # U001 ... U400
    name: str  # qualified name as in the CSV
    source_file: str  # path relative to the repository root
    csv_start: int
    csv_end: int
    cc: int
    node: ast.AST  # FunctionDef / AsyncFunctionDef
    start: int  # first line incl. decorators
    def_line: int  # line of the ``def`` keyword
    end: int

    @property
    def path(self) -> Path:
        return ROOT / self.source_file

    @property
    def short_file(self) -> str:
        return self.source_file.replace("src/pretalx/", "")


@lru_cache(maxsize=None)
def parse_file(path: Path):
    text = path.read_text(encoding="utf-8")
    return text, ast.parse(text, filename=str(path))


def _definitions(tree):
    """Yield (qualified name, node) for every function in a module."""

    def walk(node, prefix):
        for child in ast.iter_child_nodes(node):
            if isinstance(child, ast.ClassDef):
                yield from walk(child, prefix + [child.name])
            elif isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                yield ".".join(prefix + [child.name]), child
                # functions nested in functions are part of their parent unit

    yield from walk(tree, [])


def load_units():
    rows = list(csv.DictReader(CSV_PATH.open(encoding="utf-8-sig")))
    units = []
    for index, row in enumerate(rows, start=1):
        path = ROOT / row["source_file"]
        _, tree = parse_file(path)
        name = row["qualified_name"]
        candidates = [node for qn, node in _definitions(tree) if qn == name]
        if not candidates:
            raise LookupError(f"U{index:03d} {name} not found in {path}")
        csv_start = int(row["line_start"])
        node = min(candidates, key=lambda n: abs(n.lineno - csv_start))
        start = min([node.lineno] + [d.lineno for d in node.decorator_list])
        units.append(
            Unit(
                uid=f"U{index:03d}",
                name=name,
                source_file=row["source_file"],
                csv_start=csv_start,
                csv_end=int(row["line_end"]),
                cc=int(row["cyclomatic_complexity"]),
                node=node,
                start=start,
                def_line=node.lineno,
                end=node.end_lineno,
            )
        )
    return units


if __name__ == "__main__":
    units = load_units()
    moved = [u for u in units if (u.def_line, u.end) != (u.csv_start, u.csv_end)]
    print(f"{len(units)} units located; {len(moved)} differ from CSV line numbers")
    for u in moved[:15]:
        print(f"  {u.uid} {u.name}: CSV {u.csv_start}-{u.csv_end} -> {u.def_line}-{u.end}")
