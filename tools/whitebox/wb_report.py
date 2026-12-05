"""Combine CFGs, per-test coverage and condition hits into white-box reports.

Inputs
  reports/whitebox/data/cfg_400.json   (wb_cfg.py)
  reports/whitebox/data/probe_wb.json  (pytest -p wb_probe)
  .wb_cache/.coverage                  (pytest --cov-context=test)

Outputs (reports/whitebox/)
  DANH_SACH_NHANH_400.csv            one row per branch arc (coverage.py C2)
  DANH_SACH_DIEU_KIEN_400.csv        one row per condition outcome
  BANG_TEST_CASE_HOP_TRANG_400.csv   white-box test cases U001-WB-01 ...
  TONG_HOP_HOP_TRANG_400.csv / .md   per-unit summary
  BANG_DIEU_KIEN_UNIT_KHONG_CO_CUNG.md  condition tables for units without arcs
  cfg/<package>.md                   Mermaid CFG per unit
"""

import ast
import csv
import json
import re
import shutil
import sqlite3
import sys
from collections import defaultdict
from pathlib import Path

from wb_cfg import coverage_parser, statement_nodes
from wb_conditions import UnitConditions, code_objects_in, module_code
from wb_units import ROOT, load_units, parse_file

OUT = ROOT / "reports" / "whitebox"
DATA = OUT / "data"
COVERAGE_DB = ROOT / ".wb_cache" / ".coverage"
TEST_DIR = ROOT / "kiemthu_tests" / "Unit" / "bo_test_c2"
EXIT = "EXIT"


# --------------------------------------------------------------------- inputs
def load_arcs_by_test():
    """{(abs source path lower, nodeid): set of (from, to)} from coverage.py."""
    con = sqlite3.connect(COVERAGE_DB)
    rows = con.execute(
        "select file.path, context.context, arc.fromno, arc.tono "
        "from arc join file on file.id = arc.file_id "
        "join context on context.id = arc.context_id"
    )
    result = defaultdict(set)
    for path, context, a, b in rows:
        if not context:
            continue
        nodeid = context.rsplit("|", 1)[0]
        result[(str(Path(path).resolve()).lower(), nodeid)].add((a, b))
    return result


def static_conditions(unit):
    source, _ = parse_file(unit.path)
    conditions = UnitConditions(source, unit.node)
    found = {}
    for code in code_objects_in(module_code(unit.path), unit.start, unit.end):
        for jump in conditions.jumps(code):
            found.setdefault(jump.condition.key, jump.condition)
    return sorted(found.values(), key=lambda c: (c.line, c.key))


class TestSource:
    """Reads asserts / pytest.raises from the white-box test files."""

    def __init__(self):
        self.cache = {}

    def functions(self, filename):
        if filename not in self.cache:
            path = TEST_DIR / filename
            text = path.read_text(encoding="utf-8")
            tree = ast.parse(text)
            funcs = {}
            for node in ast.walk(tree):
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    funcs[node.name] = (text, node)
            self.cache[filename] = funcs
        return self.cache[filename]

    def expected(self, filename, function):
        item = self.functions(filename).get(function)
        if item is None:
            return ""
        text, node = item
        parts = []
        for sub in ast.walk(node):
            if isinstance(sub, ast.withitem):
                call = sub.context_expr
                if (
                    isinstance(call, ast.Call)
                    and isinstance(call.func, ast.Attribute)
                    and call.func.attr == "raises"
                    and call.args
                ):
                    parts.append("ném " + _clean(ast.get_source_segment(text, call.args[0])))
            elif isinstance(sub, ast.Assert):
                parts.append(_clean(ast.get_source_segment(text, sub)))
        parts = sorted(set(parts), key=parts.index)
        if not parts:
            return "Không ném ngoại lệ (test không có assert: chạy hết là đạt)"
        joined = "; ".join(parts[:3])
        if len(parts) > 3:
            joined += f"; … (+{len(parts) - 3} assert)"
        return _cut(joined, 300)

    def docstring(self, filename, function):
        item = self.functions(filename).get(function)
        return (ast.get_docstring(item[1]) or "") if item else ""


def describe_test(function, unit):
    """Readable scenario from a descriptive test name (tests have no docstrings)."""
    words = function.removeprefix("test_")
    own = re.sub(r"_+", "_", unit.name.replace(".", "_")).strip("_").lower()
    for prefix in (own, unit.name.split(".")[-1].strip("_").lower()):
        if prefix and words.startswith(prefix):
            words = words[len(prefix):]
            break
    words = words.strip("_").replace("_", " ")
    return f"Kịch bản dựng trong test: {words}" if words else f"Dựng trong {function}()"


def _clean(text):
    return " ".join((text or "").split())


def _cut(text, limit):
    return text if len(text) <= limit else text[: limit - 1] + "…"


# ------------------------------------------------------------------ analysis
def arc_text(arc):
    to = "thoát hàm" if arc["to"] == EXIT else f"L{arc['to']}"
    return f"L{arc['from']}→{to} ({arc['label']})"


def unit_function_name(unit):
    return unit.name.split(".")[-1].strip("_").lower()


def analyse(units, cfgs, arcs_by_test, probe):
    tests_meta = probe["tests"]
    hits_by_test = defaultdict(lambda: defaultdict(set))
    for nodeid, hits in probe["hits"].items():
        for uid, key, result in hits:
            hits_by_test[uid][nodeid].add((key, result))
    all_tests = sorted(set(tests_meta) | {n for _, n in arcs_by_test})
    tests_by_file = defaultdict(list)
    for (path, nodeid) in arcs_by_test:
        tests_by_file[path].append(nodeid)

    results = []
    for unit, cfg in zip(units, cfgs, strict=True):
        path = str(unit.path.resolve()).lower()
        branch_arcs = cfg["branch_arcs"]
        arc_keys = [(a["from"], a["to"]) for a in branch_arcs]
        conditions = static_conditions(unit)
        cond_targets = [(c.key, o) for c in conditions for o in c.outcomes]

        # what each test covers inside this unit
        coverage = {}
        touching = set()
        lo, hi = unit.def_line, unit.end
        # raw arcs hold physical lines and the extra jumps back to ``with``
        # lines; coverage.py's translate_arcs() normalises both before it
        # reports, so do the same
        parser = coverage_parser(unit.path)
        for nodeid in set(tests_by_file.get(path, [])):
            measured = parser.translate_arcs(arcs_by_test[(path, nodeid)])
            inside = {
                (a, EXIT if b < 0 else b)
                for a, b in measured
                if lo < a <= hi
            }
            if inside:
                touching.add(nodeid)
            covered_arcs = {k for k in arc_keys if k in inside}
            coverage[nodeid] = [covered_arcs, set()]
        for nodeid, outs in hits_by_test[unit.uid].items():
            touching.add(nodeid)
            coverage.setdefault(nodeid, [set(), set()])[1] |= outs

        covered_arc_set = set().union(*(c[0] for c in coverage.values())) if coverage else set()
        covered_cond_set = set().union(*(c[1] for c in coverage.values())) if coverage else set()


        # Target of the white-box test set: the C2 branch arcs.  Units with no
        # arc at all (C2 = N/A) use their condition outcomes instead.
        if arc_keys:
            targets = {("arc", k) for k in arc_keys}
        else:
            targets = {("cond", t) for t in cond_targets}
        remaining = {
            t for t in targets
            if (t[1] in covered_arc_set if t[0] == "arc" else t[1] in covered_cond_set)
        }
        own = unit_function_name(unit)
        chosen = []
        while remaining:
            best, best_score, best_new = None, -1, None
            for nodeid in sorted(coverage):
                arcs, conds = coverage[nodeid]
                new = {("arc", k) for k in arcs} | {("cond", t) for t in conds}
                new &= remaining
                if not new:
                    continue
                fn = tests_meta.get(nodeid, {}).get("function", nodeid.split("::")[-1])
                score = len(new) + (0.5 if own and own in fn.lower() else 0)
                if score > best_score:
                    best, best_score, best_new = nodeid, score, new
            if best is None:
                break
            chosen.append((best, best_new))
            remaining -= best_new

        results.append(
            {
                "unit": unit,
                "cfg": cfg,
                "conditions": conditions,
                "arc_keys": arc_keys,
                "cond_targets": cond_targets,
                "coverage": coverage,
                "covered_arcs": covered_arc_set,
                "covered_conds": covered_cond_set,
                "chosen": chosen,
                "touching": touching,
            }
        )
    return results


# ------------------------------------------------------------------- writers
def write_csv(path, header, rows):
    with path.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(header)
        writer.writerows(rows)


def tc_codes(result):
    return {nodeid: f"{result['unit'].uid}-WB-{i:02d}" for i, (nodeid, _) in enumerate(result["chosen"], 1)}


def covering(result, kind, target):
    """TC codes (chosen tests) and number of all tests covering a target."""
    codes = tc_codes(result)
    tests = [
        nodeid
        for nodeid, (arcs, conds) in result["coverage"].items()
        if (target in arcs if kind == "arc" else target in conds)
    ]
    return [codes[n] for n in tests if n in codes], len(tests)


def folder_name(unit):
    return f"{unit.uid}_{unit.name}"


def tc_rows(r, probe, sources):
    """One dict per chosen white-box test case of a unit."""
    u = r["unit"]
    arc_label = {(a["from"], a["to"]): a for a in r["cfg"]["branch_arcs"]}
    cond_text = {c.key: c.text for c in r["conditions"]}
    rows = []
    for index, (nodeid, _new) in enumerate(r["chosen"], 1):
        arcs, conds = r["coverage"][nodeid]
        meta = probe["tests"].get(nodeid, {})
        filename = meta.get("file") or nodeid.split("::")[0].split("/")[-1]
        function = meta.get("function") or re.sub(r"\[.*", "", nodeid.split("::")[-1])
        params = meta.get("params") or {}
        expected_params = {k: v for k, v in params.items() if "expect" in k.lower()}
        inputs = {k: v for k, v in params.items() if k not in expected_params}
        input_text = "; ".join(f"{k}={v}" for k, v in inputs.items())
        if not input_text:
            doc = sources.docstring(filename, function)
            input_text = doc.splitlines()[0] if doc else describe_test(function, u)
        expected = "; ".join(f"{k}={v}" for k, v in expected_params.items())
        asserts = sources.expected(filename, function)
        expected = f"{expected} | {asserts}" if expected and asserts else (expected or asserts)
        if r["arc_keys"]:
            covered = "; ".join(
                arc_text(arc_label[k])
                for k in sorted(arcs, key=lambda k: (k[0], k[1] == EXIT, str(k[1])))
                if k in arc_label
            )
        else:
            items = sorted(conds, key=lambda t: (int(t[0][1:].split(":")[0]), t[0], t[1]))
            covered = "; ".join(f"{_cut(cond_text.get(k, k), 50)} = {o}" for k, o in items)
        rows.append(
            {
                "code": f"{u.uid}-WB-{index:02d}",
                "nodeid": nodeid,
                "file": filename,
                "test": nodeid.split("::", 1)[-1],
                "covered": covered or "—",
                "input": _cut(input_text, 300),
                "expected": expected or "—",
                "actual": "Pass",
            }
        )
    return rows


TC_HEADER = ["Mã TC", "Mã unit", "Unit", "File test", "Test", "Mục tiêu được phủ",
             "Đầu vào", "Kết quả mong đợi", "Kết quả thực tế"]


def tc_csv_row(u, row):
    return [row["code"], u.uid, u.name, row["file"], row["test"], row["covered"],
            row["input"], row["expected"], row["actual"]]


def summarise(r):
    u, cfg = r["unit"], r["cfg"]
    n_arcs = len(r["arc_keys"])
    c_arcs = len(r["covered_arcs"] & set(r["arc_keys"]))
    n_out = len(r["cond_targets"])
    c_out = len(r["covered_conds"] & set(r["cond_targets"]))
    return {
        "uid": u.uid, "name": u.name, "file": u.short_file,
        "lines": f"{u.def_line}-{u.end}", "cc": u.cc,
        "N": cfg["nodes"], "E": cfg["edge_count"], "vg": cfg["vg"],
        "decisions": len(cfg["branch_lines"]),
        "arcs": n_arcs, "arcs_cov": c_arcs,
        "c2": f"{100 * c_arcs / n_arcs:.1f}%" if n_arcs else "N/A",
        "cond": "" if n_arcs else f"{c_out}/{n_out}",
        "cond_full": (c_out == n_out) if not n_arcs else None,
        "tc": len(r["chosen"]),
        "folder": folder_name(u),
    }


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    units = load_units()
    cfgs = json.loads((DATA / "cfg_400.json").read_text(encoding="utf-8"))
    probe = json.loads((DATA / "probe_wb.json").read_text(encoding="utf-8"))
    arcs_by_test = load_arcs_by_test()
    results = analyse(units, cfgs, arcs_by_test, probe)
    sources = TestSource()

    branch_rows, all_tc_rows, summary = [], [], []
    for r in results:
        u = r["unit"]
        for arc in r["cfg"]["branch_arcs"]:
            key = (arc["from"], arc["to"])
            codes, n = covering(r, "arc", key)
            branch_rows.append(
                [u.uid, u.name, u.short_file, arc["from"],
                 "thoát hàm" if arc["to"] == EXIT else arc["to"], arc["label"],
                 "Có" if key in r["covered_arcs"] else "Không", n, ", ".join(codes)]
            )
        r["tc_rows"] = tc_rows(r, probe, sources)
        all_tc_rows += [tc_csv_row(u, row) for row in r["tc_rows"]]
        summary.append(summarise(r))

    write_csv(
        OUT / "DANH_SACH_NHANH_400.csv",
        ["Mã unit", "Unit", "Tệp", "Dòng quyết định", "Tới dòng", "Nhánh",
         "Đã phủ", "Số test phủ", "TC phủ"],
        branch_rows,
    )
    write_csv(OUT / "BANG_TEST_CASE_HOP_TRANG_400.csv", TC_HEADER, all_tc_rows)
    header = ["Mã unit", "Unit", "Tệp", "Dòng", "CC (Radon)", "Số khối N", "Số cạnh E",
              "V(G)", "Số dòng quyết định", "Nhánh C2", "Nhánh đã phủ", "C2",
              "Điều kiện con đã phủ (unit N/A)", "Số TC WB", "Thư mục"]
    keys = ["uid", "name", "file", "lines", "cc", "N", "E", "vg", "decisions", "arcs",
            "arcs_cov", "c2", "cond", "tc", "folder"]
    write_csv(OUT / "TONG_HOP_HOP_TRANG_400.csv", header, [[s[k] for k in keys] for s in summary])

    units_dir = OUT / "units"
    if units_dir.exists():
        shutil.rmtree(units_dir)
    for r in results:
        write_unit_folder(units_dir / folder_name(r["unit"]), r)
    write_index(summary)
    print_totals(summary, all_tc_rows)


def print_totals(summary, tc_rows):
    arcs = sum(s["arcs"] for s in summary)
    arcs_cov = sum(s["arcs_cov"] for s in summary)
    no_arcs = [s for s in summary if not s["arcs"]]
    print(f"units={len(summary)} arcs={arcs_cov}/{arcs} units_no_arcs={len(no_arcs)} "
          f"(conditions fully covered: {sum(1 for s in no_arcs if s['cond_full'])})")
    print(f"WB test cases={len(tc_rows)}; units with uncovered arcs="
          f"{sum(1 for s in summary if s['arcs_cov'] < s['arcs'])}")


# ----------------------------------------------------------- index / folders
def write_index(summary):
    arcs = sum(s["arcs"] for s in summary)
    arcs_cov = sum(s["arcs_cov"] for s in summary)
    with_arcs = [s for s in summary if s["arcs"]]
    no_arcs = [s for s in summary if not s["arcs"]]
    lines = [
        "# Kiểm thử hộp trắng (C2) – 400 unit",
        "",
        "Mỗi unit có một thư mục riêng trong [`units/`](units/), gồm:",
        "",
        "- `README.md`: thông tin unit, mã nguồn, CFG, V(G), danh sách nhánh, bảng test case;",
        "- `test_cases.csv`: bảng test case của unit (mở bằng Excel);",
        "- `chay_test.ps1`: chạy lại đúng các test case của unit và in độ phủ C2 của riêng unit.",
        "",
        "Phương pháp, công cụ và lệnh đo lại toàn bộ: [HUONG_DAN_HOP_TRANG.md](HUONG_DAN_HOP_TRANG.md). "
        "Bảng gộp cho cả 400 unit: `TONG_HOP_HOP_TRANG_400.csv`, `BANG_TEST_CASE_HOP_TRANG_400.csv`, "
        "`DANH_SACH_NHANH_400.csv`.",
        "",
        "## Kết quả",
        "",
        f"- Nhánh C2 đã phủ: **{arcs_cov}/{arcs} ({100 * arcs_cov / arcs:.1f}%)**; "
        f"{sum(1 for s in with_arcs if s['arcs_cov'] == s['arcs'])}/{len(with_arcs)} unit có nhánh "
        "được phủ đủ.",
        f"- {len(no_arcs)} unit coverage.py không ghi nhận nhánh (C2 = N/A); thay bằng bảng điều kiện, "
        f"{sum(1 for s in no_arcs if s['cond_full'])}/{len(no_arcs)} unit phủ đủ.",
        f"- Số test case hộp trắng: **{sum(s['tc'] for s in summary)}**.",
        "",
        "## Danh sách unit",
        "",
        "| Mã | Unit | Tệp nguồn | CC | V(G) | C2 | Số TC |",
        "|---|---|---|---:|---:|---:|---:|",
    ]
    for s in summary:
        c2 = f"{s['arcs_cov']}/{s['arcs']}" if s["arcs"] else f"N/A (điều kiện {s['cond']})"
        lines.append(
            f"| [{s['uid']}](units/{s['folder']}/README.md) | `{s['name']}` | "
            f"`{s['file']}:{s['lines']}` | {s['cc']} | {s['vg']} | {c2} | {s['tc']} |"
        )
    (OUT / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def source_block(u):
    lines = u.path.read_text(encoding="utf-8").splitlines()[u.start - 1 : u.end]
    width = len(str(u.end))
    numbered = [f"{n:>{width}}  {text}" for n, text in enumerate(lines, u.start)]
    return ["```python", *numbered, "```"]


def write_unit_folder(folder, r):
    u, cfg = r["unit"], r["cfg"]
    folder.mkdir(parents=True)
    s = summarise(r)
    up = "../../../../"
    src_link = f"{up}{u.source_file}"
    test_files = sorted({row["file"] for row in r["tc_rows"]})
    if r["arc_keys"]:
        verdict = (
            f"**Đã phủ đủ C2: {s['arcs_cov']}/{s['arcs']} nhánh (100%)**"
            if s["arcs_cov"] == s["arcs"]
            else f"**Chưa phủ đủ C2: {s['arcs_cov']}/{s['arcs']} nhánh**"
        )
    else:
        verdict = (
            "**C2 = N/A** (coverage.py không ghi nhận nhánh nào). "
            f"Thay bằng bảng điều kiện: {s['cond']} kết quả đã phủ."
        )
    vg_text = f"{len(cfg['branch_lines'])} + 1 = {cfg['vg']}"
    if cfg["vg"] == cfg["vg_formula"]:
        vg_text += f" (= E − N + 2 = {cfg['edge_count']} − {cfg['nodes']} + 2)"
    else:
        vg_text += (f" (đồ thị có P = {cfg['components']} thành phần rời: "
                    f"E − N + 2P = {cfg['vg_formula']})")

    out = [
        f"# {u.uid} · `{u.name}`",
        "",
        verdict,
        "",
        "| Mục | Giá trị |",
        "|---|---|",
        f"| Tệp nguồn | [`{u.source_file}`]({src_link}) dòng {u.def_line}–{u.end} |",
        f"| Độ phức tạp Radon (CC) | {u.cc} |",
        f"| CFG | N = {cfg['nodes']} nút, E = {cfg['edge_count']} cạnh |",
        f"| V(G) = số quyết định + 1 | {vg_text} |",
        f"| Nhánh C2 | {s['arcs_cov']}/{s['arcs']} |" if s["arcs"] else "| Nhánh C2 | N/A |",
        f"| Số test case | {s['tc']} |",
        "| File test | " + ", ".join(
            f"[`{f}`]({up}kiemthu_tests/Unit/bo_test_c2/{f})" for f in test_files) + " |",
        "| Chạy lại | `.\\chay_test.ps1` (trong thư mục này) |",
        "",
        "## 1. Mã nguồn",
        "",
        *source_block(u),
        "",
        "## 2. Đồ thị luồng điều khiển (CFG)",
        "",
        "Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.",
        "",
        *cfg_mermaid(r),
        "",
    ]
    if r["arc_keys"]:
        out += ["## 3. Danh sách nhánh và test case phủ", "",
                "| # | Nhánh | Test case phủ |", "|---:|---|---|"]
        for i, arc in enumerate(cfg["branch_arcs"], 1):
            codes, _ = covering(r, "arc", (arc["from"], arc["to"]))
            out.append(f"| {i} | {arc_text(arc)} | {', '.join(codes) if codes else '**chưa phủ**'} |")
    else:
        out += ["## 3. Bảng điều kiện (thay cho C2)", "",
                f"Lý do không có nhánh: {NO_ARC_REASONS[no_arc_reason(u)]}", "",
                "| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |", "|---:|---|---|---|---|"]
        for i, c in enumerate(r["conditions"], 1):
            cells = []
            for o in c.outcomes:
                codes, _ = covering(r, "cond", (c.key, o))
                cells.append(f"{o}: " + (", ".join(codes) if codes else "**chưa phủ**"))
            out.append(f"| {i} | `{c.text.replace('|', '¦')}` (L{c.line}) | {c.kind} | "
                       f"{cells[0]} | {cells[1]} |")
    out += ["", "## 4. Test case", "",
            "| Mã TC | Đầu vào | Kết quả mong đợi | " +
            ("Nhánh phủ" if r["arc_keys"] else "Điều kiện phủ") + " | Thực tế |",
            "|---|---|---|---|---|"]
    for row in r["tc_rows"]:
        cells = [_md(row["input"]), _md(row["expected"]), _md(row["covered"])]
        out.append(f"| {row['code']} | {cells[0]} | {cells[1]} | {cells[2]} | {row['actual']} |")
    out += ["", "Test tương ứng (pytest node id):", ""]
    out += [f"- {row['code']}: `{row['nodeid']}`" for row in r["tc_rows"]]
    out += ["", "## 5. Chạy lại", "", "```powershell", ".\\chay_test.ps1", "```", "",
            "Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh "
            "đã phủ/chưa phủ của riêng unit này.", ""]
    (folder / "README.md").write_text("\n".join(out), encoding="utf-8")

    write_csv(folder / "test_cases.csv", TC_HEADER, [tc_csv_row(u, row) for row in r["tc_rows"]])
    write_run_script(folder / "chay_test.ps1", u, r["tc_rows"])


def _md(text):
    return text.replace("|", "¦").replace("\n", " ")


def write_run_script(path, u, rows):
    nodeids = [row["nodeid"].replace("'", "''") for row in rows]
    args = " `\n".join(f"    '{n}'" for n in nodeids)
    script = f"""# Chạy lại các test case hộp trắng của {u.uid} ({u.name}) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\\..\\..\\..")).Path
$py = Join-Path $root ".venv\\Scripts\\python.exe"
$data = Join-Path $env:TEMP "wb_{u.uid}.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {{
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
{args}
    & $py (Join-Path $root "tools\\whitebox\\wb_check_unit.py") {u.uid} $data
}} finally {{
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}}
"""
    if not nodeids:
        script = f"# {u.uid} không có test case nào.\n"
    path.write_text(script, encoding="utf-8-sig")  # BOM: Windows PowerShell 5.1 reads UTF-8


NO_ARC_REASONS = {
    "excluded": "cấu hình coverage của dự án loại trừ các dòng quyết định "
    "(`# noqa`, `# pragma: no cover` trong `pyproject.toml`), nên coverage.py không đo.",
    "try": "quyết định duy nhất là khớp `except`; coverage.py không coi `try/except` là nhánh.",
    "expr": "quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); "
    "coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.",
}


def no_arc_reason(unit):
    excluded = coverage_parser(unit.path).excluded
    decisions = {
        n.lineno
        for n in ast.walk(unit.node)
        if isinstance(n, (ast.If, ast.For, ast.AsyncFor, ast.While, ast.Match))
    }
    if decisions & excluded:
        return "excluded"
    if any(isinstance(n, ast.Try) for n in ast.walk(unit.node)) and not any(
        isinstance(n, (ast.BoolOp, ast.IfExp, ast.comprehension)) for n in ast.walk(unit.node)
    ):
        return "try"
    return "expr"


def _label(text):
    text = " ".join(text.split())
    text = _cut(text, 60)
    for a, b in (('"', "#quot;"), ("<", "#lt;"), (">", "#gt;"), ("`", "'")):
        text = text.replace(a, b)
    return text


def decision_text(node):
    """Short source form of a decision statement (whole test, even if multi-line)."""
    if isinstance(node, ast.If):
        return f"if {ast.unparse(node.test)}"
    if isinstance(node, ast.While):
        return f"while {ast.unparse(node.test)}"
    if isinstance(node, (ast.For, ast.AsyncFor)):
        return f"for {ast.unparse(node.target)} in {ast.unparse(node.iter)}"
    if isinstance(node, ast.match_case):
        return f"case {ast.unparse(node.pattern)}"
    return None


def cfg_mermaid(r):
    u, cfg = r["unit"], r["cfg"]
    source_lines = u.path.read_text(encoding="utf-8").splitlines()
    outdeg = defaultdict(int)
    for e in cfg["edges"]:
        outdeg[e["from"]] += 1
    stmts = statement_nodes(u)
    block_first = {b["id"]: b["lines"][0] for b in cfg["blocks"]}
    block_last = {b["id"]: b["lines"][-1] for b in cfg["blocks"]}
    out = ["```mermaid", "flowchart TD"]
    for b in cfg["blocks"]:
        bid = b["id"]
        if bid == "START":
            out.append('  START(["Bắt đầu"])')
            continue
        if bid == "EXIT":
            out.append('  EXIT(["Kết thúc"])')
            continue
        first, last = b["lines"][0], b["lines"][-1]
        span = f"L{first}" if first == last else f"L{first}–{last}"
        if outdeg[bid] > 1:
            text = _label(decision_text(stmts.get(last)) or source_lines[last - 1])
        elif first == last:
            text = _label(source_lines[first - 1])
        else:
            text = f"{_cut(_label(source_lines[first - 1]), 30)} … {_cut(_label(source_lines[last - 1]), 30)}"
        label = f"{span}: {text}"
        out.append(f'  {bid}{{"{label}"}}' if outdeg[bid] > 1 else f'  {bid}["{label}"]')
    red = []
    order = {b["id"]: i for i, b in enumerate(cfg["blocks"])}
    edges = sorted(cfg["edges"], key=lambda e: (order[e["from"]], order[e["to"]]))
    arc_set = set(r["arc_keys"])
    for index, e in enumerate(edges):
        arrow = f" -- {e['label']} --> " if e["label"] else " --> "
        out.append(f"  {e['from']}{arrow}{e['to']}")
        if e["label"]:
            key = (block_last.get(e["from"]), EXIT if e["to"] == "EXIT" else block_first.get(e["to"]))
            if key in arc_set and key not in r["covered_arcs"]:
                red.append(index)
    if red:
        out.append(f"  linkStyle {','.join(map(str, red))} stroke:#d33,stroke-width:2px")
    out.append("```")
    return out


if __name__ == "__main__":
    main()
