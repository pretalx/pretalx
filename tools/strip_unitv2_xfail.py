"""Remove pytest.mark.xfail from Unit_v2/bo_test_hop_den/*.py (preserving the
NGHI LOI reason as a comment) and replace XFAIL with Fail in units_v2/*/bo_test_hop_den.{md,csv}.
"""

from __future__ import annotations

import ast
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BB_DIR = ROOT / "kiemthu_tests" / "Unit_v2" / "bo_test_hop_den"
UNITS_V2 = ROOT / "units_v2"


def strip_xfail_from_py(py_path: Path) -> int:
    src = py_path.read_text(encoding="utf-8")
    if "xfail" not in src:
        return 0

    orig = src
    # 1. Remove decorator lines: @pytest.mark.xfail(...) (single-line or multi-line)
    # Use AST to find exact line spans of @pytest.mark.xfail decorators on functions
    tree = ast.parse(src)
    lines = src.splitlines(keepends=True)
    remove_spans: list[tuple[int, int, str]] = []

    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            for dec in node.decorator_list:
                dec_txt = ast.unparse(dec)
                if "xfail" in dec_txt:
                    reason = ""
                    if isinstance(dec, ast.Call):
                        for kw in dec.keywords:
                            if kw.arg == "reason" and isinstance(kw.value, ast.Constant):
                                reason = str(kw.value.value)
                    remove_spans.append((dec.lineno, dec.end_lineno or dec.lineno, reason))

    if remove_spans:
        # Apply from bottom to top
        for s_ln, e_ln, reason in sorted(remove_spans, reverse=True):
            indent = re.match(r"^(\s*)", lines[s_ln - 1]).group(1)
            comment = f"{indent}# {reason}\n" if reason else ""
            lines[s_ln - 1 : e_ln] = [comment] if comment else []
        src = "".join(lines)

    # 2. Remove marks=pytest.mark.xfail(...) inside pytest.param(..., marks=pytest.mark.xfail(...))
    # Handle nested parens cleanly with a small scanner
    while "marks=pytest.mark.xfail(" in src or "marks=[pytest.mark.xfail(" in src:
        idx = src.find("marks=pytest.mark.xfail(")
        if idx == -1:
            idx = src.find("marks=[pytest.mark.xfail(")
        # Find preceding comma
        start = idx
        while start > 0 and src[start - 1] in " \t\r\n":
            start -= 1
        if start > 0 and src[start - 1] == ",":
            start -= 1
        # Match balanced parens/brackets from the first '(' or '[' after 'marks='
        open_pos = src.find("(", idx)
        if src[idx : idx + 7] == "marks=[":
            open_pos = idx + 6
        depth = 0
        pos = open_pos
        while pos < len(src):
            ch = src[pos]
            if ch in "([":
                depth += 1
            elif ch in ")]":
                depth -= 1
                if depth == 0:
                    pos += 1
                    break
            pos += 1
        src = src[:start] + src[pos:]

    if src != orig:
        ast.parse(src)  # Verify valid Python syntax
        py_path.write_text(src, encoding="utf-8")
        return 1
    return 0


def update_docs() -> int:
    changed = 0
    for u_dir in sorted(UNITS_V2.glob("V2-*")):
        for fname in ("bo_test_hop_den.md", "bo_test_hop_den.csv"):
            p = u_dir / fname
            if not p.is_file():
                continue
            txt = p.read_text(encoding="utf-8")
            new_txt = (
                txt.replace("| **XFAIL** |", "| **Fail** |")
                .replace(",XFAIL\r\n", ",Fail\r\n")
                .replace(",XFAIL\n", ",Fail\n")
                .replace("XFAIL (NGHI LỖI:", "Fail (NGHI LỖI:")
                .replace("XFAIL (", "Fail (")
            )
            if new_txt.endswith(",XFAIL"):
                new_txt = new_txt[:-6] + ",Fail"
            if new_txt != txt:
                p.write_text(new_txt, encoding="utf-8")
                changed += 1
    return changed


def main() -> None:
    py_changed = 0
    remaining = []
    for p in sorted(BB_DIR.glob("test_V2_*.py")):
        py_changed += strip_xfail_from_py(p)
        if "xfail" in p.read_text(encoding="utf-8"):
            remaining.append(p.name)
    doc_changed = update_docs()
    print(f"Stripped xfail from {py_changed} pytest files; remaining with 'xfail': {len(remaining)} {remaining}")
    print(f"Updated {doc_changed} bo_test_hop_den md/csv files from XFAIL to Fail.")


if __name__ == "__main__":
    main()
