"""Create a stratified sample of callable units with Radon decision paths."""

from __future__ import annotations

import argparse
import csv
import json
import random
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


BANDS = (
    ("CC 2-5", lambda cc: 2 <= cc <= 5, 0.50),
    ("CC 6-10", lambda cc: 6 <= cc <= 10, 0.25),
    ("CC 11+", lambda cc: cc >= 11, 0.25),
)
FIELDS = [
    "member",
    "unit_type",
    "qualified_name",
    "source_file",
    "line_start",
    "line_end",
    "cyclomatic_complexity",
    "complexity_rank",
    "complexity_band",
    "black_box_techniques",
    "white_box_target_C1_or_C2",
    "test_file",
    "status",
]


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Select branch-bearing function/method units by CC bands."
    )
    parser.add_argument("--inventory", type=Path, default=Path("reports/unit_inventory.csv"))
    parser.add_argument("--output", type=Path, default=Path("reports/unit_branch_sample_400.csv"))
    parser.add_argument("--count", type=int, default=400)
    parser.add_argument("--seed", type=int, default=20261202)
    args = parser.parse_args()

    if args.count < 1:
        parser.error("--count must be at least 1")
    if not args.inventory.is_file():
        parser.error(f"Inventory CSV not found: {args.inventory}; run count_testable_units.py first")

    with args.inventory.open(encoding="utf-8-sig", newline="") as stream:
        candidates = [
            row
            for row in csv.DictReader(stream)
            if row["unit_type"] in {"function", "method"}
            and int(row["cyclomatic_complexity"]) > 1
        ]

    bands: dict[str, list[dict[str, str]]] = {
        label: [
            row for row in candidates if predicate(int(row["cyclomatic_complexity"]))
        ]
        for label, predicate, _ in BANDS
    }
    quotas = {
        BANDS[0][0]: round(args.count * BANDS[0][2]),
        BANDS[1][0]: round(args.count * BANDS[1][2]),
    }
    quotas[BANDS[2][0]] = args.count - sum(quotas.values())

    shortages = {
        band: f"need {quota}, found {len(bands[band])}"
        for band, quota in quotas.items()
        if len(bands[band]) < quota
    }
    if shortages:
        parser.error(f"Not enough candidates for requested stratification: {shortages}")

    rng = random.Random(args.seed)
    selected: list[dict[str, str]] = []
    for label, _, _ in BANDS:
        selected.extend(rng.sample(bands[label], quotas[label]))
    for row in selected:
        cc = int(row["cyclomatic_complexity"])
        row["complexity_band"] = next(label for label, test, _ in BANDS if test(cc))
    selected.sort(
        key=lambda row: (
            -int(row["cyclomatic_complexity"]),
            row["source_file"],
            int(row["line_start"]),
            row["qualified_name"],
        )
    )

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows({field: row.get(field, "") for field in FIELDS} for row in selected)

    output_json = args.output.with_suffix(".json")
    stats = Counter(row["complexity_band"] for row in selected)
    summary = {
        "tool": "Radon inventory + deterministic stratified sampling",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "inventory_csv": args.inventory.as_posix(),
        "selection_rule": "Radon function/method blocks only, cyclomatic complexity > 1",
        "class_blocks_excluded": "Class CC aggregates method CC; excluded to avoid double counting executable units.",
        "sample_size": len(selected),
        "seed": args.seed,
        "eligible_candidates": len(candidates),
        "eligible_by_band": {label: len(bands[label]) for label, _, _ in BANDS},
        "quotas_and_selected_by_band": {
            label: {"quota": quotas[label], "selected": stats[label]}
            for label, _, _ in BANDS
        },
        "complexity_range_selected": {
            "min_cc": min(int(row["cyclomatic_complexity"]) for row in selected),
            "max_cc": max(int(row["cyclomatic_complexity"]) for row in selected),
        },
    }
    output_json.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"Eligible callable units with CC > 1: {len(candidates)}")
    print(f"Selected: {len(selected)} (seed {args.seed})")
    for label, _, _ in BANDS:
        print(f"{label}: {stats[label]} selected from {len(bands[label])}")
    print(f"CC range: {summary['complexity_range_selected']['min_cc']}-{summary['complexity_range_selected']['max_cc']}")
    print(f"CSV: {args.output}")
    print(f"JSON: {output_json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
