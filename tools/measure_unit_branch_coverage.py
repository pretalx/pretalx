import argparse
import ast
import json
import subprocess
import sys
import tempfile
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(
        description="Run tests and report branch coverage for one Python function."
    )
    parser.add_argument("test_file")
    parser.add_argument("source_file")
    parser.add_argument("function")
    args = parser.parse_args()

    root = Path(__file__).resolve().parents[2]

    def resolve(path):
        path = Path(path)
        return path.resolve() if path.is_absolute() else (root / path).resolve()

    test_file = resolve(args.test_file)
    source_file = resolve(args.source_file)
    if not test_file.is_file():
        parser.error(f"Test file not found: {test_file}")
    if not source_file.is_file():
        parser.error(f"Source file not found: {source_file}")

    source_root = (root / "src").resolve()
    try:
        module = source_file.relative_to(source_root).with_suffix("")
    except ValueError:
        parser.error(f"Source file must be inside {source_root}")
    module_name = ".".join(module.parts)

    with source_file.open(encoding="utf-8") as file:
        tree = ast.parse(file.read(), filename=str(source_file))
    function = next(
        (
            node
            for node in ast.walk(tree)
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
            and node.name == args.function
        ),
        None,
    )
    if function is None:
        parser.error(f"Function not found: {args.function}")

    with tempfile.TemporaryDirectory() as temp_dir:
        report_path = Path(temp_dir) / "coverage.json"
        command = [
            sys.executable,
            "-m",
            "pytest",
            str(test_file.relative_to(root)),
            f"--cov={module_name}",
            "--cov-branch",
            f"--cov-report=json:{report_path}",
            "--cov-fail-under=0",
            "-q",
        ]
        result = subprocess.run(
            command, cwd=root, capture_output=True, text=True, check=False
        )
        if result.returncode:
            print(result.stdout, end="")
            print(result.stderr, end="", file=sys.stderr)
            return result.returncode

        with report_path.open(encoding="utf-8") as file:
            report = json.load(file)

    source_name = source_file.relative_to(root).as_posix()
    report_name = next(
        (
            name
            for name in report["files"]
            if name.replace("\\", "/").endswith(source_name)
        ),
        None,
    )
    if report_name is None:
        parser.error(f"Coverage report does not include {source_name}")

    file_coverage = report["files"][report_name]
    start, end = function.lineno, function.end_lineno
    executed = [
        arc
        for arc in file_coverage.get("executed_branches", [])
        if start <= arc[0] <= end
    ]
    missing = [
        arc
        for arc in file_coverage.get("missing_branches", [])
        if start <= arc[0] <= end
    ]
    total = len(executed) + len(missing)
    if not total:
        print(f"{args.function}: no branch arcs reported")
        return 2

    percentage = round(100 * len(executed) / total)
    print(f"{args.function}: {percentage}% ({len(executed)}/{total} branches)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
