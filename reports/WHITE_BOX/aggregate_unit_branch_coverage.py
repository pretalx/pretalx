import argparse
import csv
import json
from pathlib import Path


def normalize(path):
    return str(path).replace("\\", "/").lstrip("./").lower()


def main():
    parser = argparse.ArgumentParser(
        description="Write per-unit branch coverage for an inventory CSV."
    )
    parser.add_argument("--csv", required=True)
    parser.add_argument("--coverage-json", required=True)
    parser.add_argument("--output", required=True, help="Markdown report path")
    parser.add_argument("--limit", type=int, default=400)
    args = parser.parse_args()

    inventory = Path(args.csv)
    coverage_path = Path(args.coverage_json)
    output = Path(args.output)
    if args.limit < 1:
        parser.error("--limit must be positive")
    if not inventory.is_file() or not coverage_path.is_file():
        parser.error("Inventory CSV and coverage JSON must both exist")

    with inventory.open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file))[: args.limit]
    with coverage_path.open(encoding="utf-8") as file:
        files = json.load(file).get("files", {})

    normalized_files = {normalize(path): data for path, data in files.items()}
    results = []
    for row in rows:
        source = normalize(row["source_file"])
        matches = [
            data for path, data in normalized_files.items() if path.endswith(source)
        ]
        if len(matches) != 1:
            results.append((row, 0, 0, "Not measured"))
            continue

        file_coverage = matches[0]
        start, end = int(row["line_start"]), int(row["line_end"])
        executed = {
            tuple(arc)
            for arc in file_coverage.get("executed_branches", [])
            if start <= arc[0] <= end
        }
        missing = {
            tuple(arc)
            for arc in file_coverage.get("missing_branches", [])
            if start <= arc[0] <= end
        }
        total = len(executed) + len(missing)
        if total == 0:
            status = "No branch arcs reported"
        elif missing:
            status = "Not run" if not executed else "Partial"
        else:
            status = "Covered"
        results.append((row, len(executed), total, status))

    output.parent.mkdir(parents=True, exist_ok=True)
    measurable = [result for result in results if result[2]]
    executed_total = sum(result[1] for result in measurable)
    branches_total = sum(result[2] for result in measurable)
    covered_units = sum(result[3] == "Covered" for result in results)
    no_arcs = sum(result[3] == "No branch arcs reported" for result in results)
    not_measured = sum(result[3] == "Not measured" for result in results)
    overall = (
        f"{executed_total}/{branches_total} "
        f"({100 * executed_total / branches_total:.1f}%)"
        if branches_total
        else "N/A"
    )

    lines = [
        f"# Branch coverage: first {len(rows)} units",
        "",
        f"- Unit rows: **{len(rows)}**",
        f"- Units with measurable branches: **{len(measurable)}**",
        f"- Units with all measured branches covered: **{covered_units}**",
        f"- Units with no branch arcs reported: **{no_arcs}**",
        f"- Source files not measured: **{not_measured}**",
        f"- Combined measured branch arcs: **{overall}**",
        "",
        (
            "> `No branch arcs reported` is N/A, not 100%. Radon CC and coverage.py "
            "branch arcs are different measurements; a unit may have CC > 1 without "
            "coverage.py reporting branch arcs in its line range."
        ),
        "",
        "| # | Unit | Source location | CC | Branches covered | C2 | Result |",
        "| ---: | --- | --- | ---: | ---: | ---: | --- |",
    ]
    for index, (row, executed, total, status) in enumerate(results, start=1):
        source_path = row["source_file"]
        start, end = row["line_start"], row["line_end"]
        location = f"`{source_path}:{start}-{end}`"
        if total:
            percent = 100 * executed / total
            c2 = f"{percent:.1f}%"
            branch_count = f"{executed}/{total}"
        else:
            c2 = "N/A"
            branch_count = "—"
        unit = f"`{row['qualified_name']}` ({row['unit_type']})"
        lines.append(
            f"| {index} | {unit} | {location} | "
            f"{row['cyclomatic_complexity']} | {branch_count} | {c2} | {status} |"
        )

    output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote readable Markdown report: {output}")
    print(
        f"Units: {len(rows)}; measurable branch arcs: {overall}; "
        f"no branch arcs: {no_arcs}; not measured: {not_measured}."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
