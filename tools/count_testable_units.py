"""Inventory Python test targets with Radon's cyclomatic-complexity parser."""

from __future__ import annotations

import argparse
import csv
import json
import math
import random
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from radon import __version__ as radon_version
from radon.complexity import cc_rank, cc_visit


EXCLUDED_DIRS = {
    "migrations",
    "local",
    "tests",
    "legacy-tests",
    "screenshots",
    "node_modules",
}
EXCLUDED_FILES = {
    "__main__.py",
    "_build.py",
    "celery_app.py",
    "legacy.py",
    "manage.py",
    "shims.py",
    "urls.py",
    "wsgi.py",
}
EXCLUDED_PATH_SUFFIXES = {
    Path("management/commands/devserver.py"),
    Path("management/commands/makemessages.py"),
    Path("management/commands/rebuild.py"),
}
CSV_FIELDS = [
    "unit_type",
    "qualified_name",
    "source_file",
    "line_start",
    "line_end",
    "cyclomatic_complexity",
    "complexity_rank",
    "selected_for_sample",
]


def is_in_scope(path: Path, source_root: Path) -> bool:
    relative = path.relative_to(source_root)
    if any(part in EXCLUDED_DIRS for part in relative.parts):
        return False
    if path.name in EXCLUDED_FILES or path.name.startswith(
        ("settings", "test_settings")
    ):
        return False
    return not any(relative.as_posix().endswith(suffix.as_posix()) for suffix in EXCLUDED_PATH_SUFFIXES)


def inventory(source_root: Path) -> tuple[list[dict[str, object]], list[dict[str, str]]]:
    units: list[dict[str, object]] = []
    parse_errors: list[dict[str, str]] = []
    for path in sorted(source_root.rglob("*.py")):
        if not is_in_scope(path, source_root):
            continue
        try:
            blocks = cc_visit(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, SyntaxError, ValueError) as error:
            parse_errors.append({"source_file": path.as_posix(), "error": str(error)})
            continue

        try:
            relative_path = path.relative_to(Path.cwd()).as_posix()
        except ValueError:
            relative_path = path.relative_to(source_root.parent).as_posix()
        for block in blocks:
            block_type = type(block).__name__
            if block_type == "Class":
                unit_type = "class"
                qualified_name = block.name
                complexity = block.real_complexity
            elif block_type == "Function":
                unit_type = "method" if block.is_method else "function"
                qualified_name = (
                    f"{block.classname}.{block.name}"
                    if block.is_method
                    else block.name
                )
                complexity = block.complexity
            else:
                continue

            units.append(
                {
                    "unit_type": unit_type,
                    "qualified_name": qualified_name,
                    "source_file": relative_path,
                    "line_start": block.lineno,
                    "line_end": block.endline,
                    "cyclomatic_complexity": complexity,
                    "complexity_rank": cc_rank(complexity),
                    "selected_for_sample": False,
                }
            )
    return units, parse_errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Count production Python test targets using Radon blocks."
    )
    parser.add_argument("--source", type=Path, default=Path("src/pretalx"))
    parser.add_argument("--output", type=Path, default=Path("reports/unit_inventory.csv"))
    parser.add_argument("--sample-percent", type=float, default=10.0)
    parser.add_argument("--seed", type=int, default=20261202)
    args = parser.parse_args()

    source_root = args.source.resolve()
    output_csv = args.output.resolve()
    if not source_root.is_dir():
        parser.error(f"Source directory does not exist: {source_root}")
    if not 0 <= args.sample_percent <= 100:
        parser.error("--sample-percent must be between 0 and 100")

    units, parse_errors = inventory(source_root)
    if not units:
        parser.error("Radon did not return any in-scope blocks")

    sample_size = math.ceil(len(units) * args.sample_percent / 100)
    sample_indexes = set(random.Random(args.seed).sample(range(len(units)), sample_size))
    for index, unit in enumerate(units):
        unit["selected_for_sample"] = index in sample_indexes

    output_csv.parent.mkdir(parents=True, exist_ok=True)
    with output_csv.open("w", newline="", encoding="utf-8-sig") as stream:
        writer = csv.DictWriter(stream, fieldnames=CSV_FIELDS)
        writer.writeheader()
        writer.writerows(units)

    counts = Counter(str(unit["unit_type"]) for unit in units)
    callable_count = counts["function"] + counts["method"]
    summary = {
        "tool": "Radon",
        "tool_version": radon_version,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "source_root": source_root.as_posix(),
        "counting_rule": (
            "One target per Radon function, method, and class block. A property "
            "is represented by its method block and is not counted twice."
        ),
        "sample_percent": args.sample_percent,
        "sample_seed": args.seed,
        "sample_rounding": "ceil",
        "counts": {
            "functions": counts["function"],
            "methods_including_properties": counts["method"],
            "classes": counts["class"],
            "callable_units_functions_plus_methods": callable_count,
            "total_targets_including_classes": len(units),
            "sample_targets": sample_size,
        },
        "excluded_rules": {
            "directory_names": sorted(EXCLUDED_DIRS),
            "file_names": sorted(EXCLUDED_FILES),
            "file_prefixes": ["settings", "test_settings"],
            "path_suffixes": sorted(s.as_posix() for s in EXCLUDED_PATH_SUFFIXES),
        },
        "parse_errors": parse_errors,
    }
    output_json = output_csv.with_suffix(".json")
    output_json.write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    print(f"Radon {radon_version}")
    print(f"Functions: {counts['function']}")
    print(f"Methods (properties included): {counts['method']}")
    print(f"Classes: {counts['class']}")
    print(f"Callable units: {callable_count}")
    print(f"Total targets including classes: {len(units)}")
    print(f"Selected {args.sample_percent:g}% sample: {sample_size} (seed {args.seed})")
    print(f"CSV: {output_csv}")
    print(f"JSON: {output_json}")
    if parse_errors:
        print(f"WARNING: {len(parse_errors)} file(s) could not be parsed", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
