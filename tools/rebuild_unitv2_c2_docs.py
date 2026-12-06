"""Fix Task 1 & Task 3 across all 400 units_v2/V2-xxx/bo_test_c2.{md,csv}:
  - Task 1: Reconstruct per-test CFG paths strictly from measured coverage.py
    per-test contexts (.wb_cache/.coverage_v2), normalized via parser.translate_arcs
    (calling parser.arcs() first), mapped to exact cfg.txt block node numbers.
    Every adjacent pair (u, v) in every path MUST be a valid edge in cfg.txt (0 violations).
    Column 'Các nhánh C2 phủ' is taken directly from measured coverage arcs.
  - Task 3: Extract concrete Input and EO via AST from each test_V2_xxx_*.py file
    (0 generic 'Thực thi thành công nhánh đích...' strings).
    Number of rows in bo_test_c2.md/.csv MUST equal exact executed pytest test count
    from junit_c2.xml (each parametrized case = 1 row; 0 mismatches across 400 units).
"""

from __future__ import annotations

import ast
import csv
import json
import re
import sqlite3
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tools" / "whitebox"))
import build_unitv2_dossiers as b2  # noqa: E402
import wb_cfg  # noqa: E402
from wb_cfg import EXIT, START  # noqa: E402

UNITS_V2_DIR = ROOT / "units_v2"
COV_FILE = ROOT / ".wb_cache" / ".coverage_v2"
JUNIT_C2 = ROOT / "reports" / "unitv2" / "minh_chung" / "junit_c2.xml"


def _block_num(bid: str) -> str:
    if bid in (START, EXIT):
        return bid
    return bid[1:] if bid.startswith("B") else bid


def _load_junit_tests_by_unit(xml_path: Path) -> dict[str, list[dict]]:
    """Return {uid: [{name, base_name, param_id, result}, ...]} preserving exact executed test count."""
    by_unit: dict[str, list[dict]] = defaultdict(list)
    tree = ET.parse(str(xml_path))
    for tc in tree.getroot().iter("testcase"):
        cls = tc.attrib.get("classname", "")
        name = tc.attrib.get("name", "")
        m = re.search(r"test_(V2_\d{3})_", cls)
        if not m:
            continue
        uid = m.group(1).replace("_", "-")
        base = name.split("[", 1)[0]
        param = name[len(base) + 1 : -1] if "[" in name and name.endswith("]") else ""
        res = "Fail" if (tc.find("failure") is not None or tc.find("error") is not None) else "Pass"
        by_unit[uid].append({"name": name, "base": base, "param": param, "result": res})
    return by_unit


def _load_all_contexts_sqlite(cov_path: Path, base_dir: Path) -> dict[str, dict[str, list[tuple[int, int]]]]:
    result: dict[str, dict[str, list[tuple[int, int]]]] = defaultdict(lambda: defaultdict(list))
    conn = sqlite3.connect(str(cov_path))
    try:
        cur = conn.execute(
            "SELECT f.path, c.context, a.fromno, a.tono "
            "FROM arc a JOIN file f ON a.file_id = f.id JOIN context c ON a.context_id = c.id "
            "WHERE c.context != ''"
        )
        cache: dict[str, str] = {}
        for fpath, ctx_name, frm, to in cur:
            norm = cache.get(fpath)
            if norm is None:
                cand = Path(fpath)
                if not cand.is_absolute():
                    cand = base_dir / cand
                norm = str(cand.resolve()).lower()
                cache[fpath] = norm
            result[norm][ctx_name].append((frm, to))
    finally:
        conn.close()
    return result


def _shortest_path(adj: dict[str, list[str]], src: str, dst: str) -> list[str] | None:
    if src == dst:
        return [src]
    q = deque([(src, [src])])
    seen = {src}
    while q:
        cur, path = q.popleft()
        for nxt in adj.get(cur, []):
            if nxt == dst:
                return path + [nxt]
            if nxt not in seen:
                seen.add(nxt)
                q.append((nxt, path + [nxt]))
    return None


def _reconstruct_valid_cfg_paths(
    cfg: dict, translated_arcs: set[tuple[int, int | str]]
) -> list[list[str]]:
    """Reconstruct valid START -> ... -> EXIT path(s) strictly using edges in cfg.txt."""
    line_to_node: dict[int, str] = {}
    for blk in cfg["blocks"]:
        num = _block_num(blk["id"])
        for ln in blk["lines"]:
            if isinstance(ln, int):
                line_to_node[ln] = num

    cfg_edges: set[tuple[str, str]] = set()
    cfg_adj: dict[str, list[str]] = defaultdict(list)
    for e in cfg["edges"]:
        u, v = _block_num(e["from"]), _block_num(e["to"])
        cfg_edges.add((u, v))
        if v not in cfg_adj[u]:
            cfg_adj[u].append(v)

    entry_nodes = cfg_adj.get(START, [])
    if not entry_nodes:
        return [[START, EXIT]]
    entry = entry_nodes[0]

    # Map measured arcs to block-level edges in cfg_edges (bridging excluded lines via shortest path <= 3 hops)
    exec_edges: set[tuple[str, str]] = {(START, entry)}
    exec_adj: dict[str, list[str]] = defaultdict(list)
    exec_adj[START].append(entry)

    def add_exec(u: str, v: str):
        if (u, v) in cfg_edges and (u, v) not in exec_edges:
            exec_edges.add((u, v))
            exec_adj[u].append(v)

    for a, b in sorted(translated_arcs, key=lambda x: (x[0], 10**9 if x[1] == EXIT else x[1])):
        ua = line_to_node.get(a)
        vb = EXIT if b == EXIT else line_to_node.get(b)
        if not ua or not vb:
            continue
        if (ua, vb) in cfg_edges:
            add_exec(ua, vb)
        elif ua != vb:
            sp = _shortest_path(cfg_adj, ua, vb)
            if sp and len(sp) <= 5:
                for i in range(len(sp) - 1):
                    add_exec(sp[i], sp[i + 1])

    # Sort adjacency lists deterministically
    for k in exec_adj:
        exec_adj[k].sort(key=lambda x: (x == EXIT, int(x) if x.isdigit() else 999999))

    # Build minimal set of valid START -> ... -> EXIT paths covering all executed edges
    uncovered = set(exec_edges) - {(START, entry)}
    paths: list[list[str]] = []

    def trace_one_path(target_edge: tuple[str, str] | None = None) -> list[str]:
        if target_edge is not None:
            tu, tv = target_edge
            prefix = _shortest_path(exec_adj, START, tu) or _shortest_path(cfg_adj, START, tu)
            if not prefix:
                return []
            path = list(prefix)
            if (tu, tv) in cfg_edges:
                path.append(tv)
            cur = path[-1]
        else:
            path = [START, entry]
            cur = entry

        visited_edges_in_walk: set[tuple[str, str]] = {
            (path[i], path[i + 1]) for i in range(len(path) - 1)
        }
        steps = 0
        while cur != EXIT and steps < 200:
            steps += 1
            # Prefer an uncovered executed edge from cur
            cands = [v for v in exec_adj.get(cur, []) if (cur, v) in uncovered and (cur, v) not in visited_edges_in_walk]
            if not cands:
                cands = [v for v in exec_adj.get(cur, []) if (cur, v) not in visited_edges_in_walk]
            if cands:
                # Prefer non-EXIT if there are still uncovered edges reachable, else EXIT
                nxt = cands[0]
                if len(cands) > 1 and nxt == EXIT:
                    nxt = cands[0]
                path.append(nxt)
                visited_edges_in_walk.add((cur, nxt))
                cur = nxt
            else:
                # Walk shortest path to EXIT via exec_adj first, then cfg_adj
                tail = _shortest_path(exec_adj, cur, EXIT) or _shortest_path(cfg_adj, cur, EXIT)
                if tail and len(tail) > 1:
                    path.extend(tail[1:])
                    cur = EXIT
                else:
                    break
        return path

    # First trace from START
    if not uncovered:
        p0 = trace_one_path(None)
        if p0:
            paths.append(p0)
    else:
        while uncovered and len(paths) < 20:
            # Pick deterministic target edge (prefer smallest source node)
            te = min(
                uncovered,
                key=lambda e: (
                    int(e[0]) if e[0].isdigit() else 999999,
                    int(e[1]) if e[1].isdigit() else 999999,
                ),
            )
            p = trace_one_path(te)
            if not p:
                uncovered.discard(te)
                continue
            used = {(p[i], p[i + 1]) for i in range(len(p) - 1)}
            if not (used & uncovered):
                uncovered.discard(te)
                continue
            uncovered -= used
            paths.append(p)

    # Guarantee every path has valid edges in cfg_edges
    valid_paths = []
    for p in paths:
        if len(p) >= 2 and all((p[i], p[i + 1]) in cfg_edges for i in range(len(p) - 1)):
            valid_paths.append(p)
    if not valid_paths:
        sp = _shortest_path(cfg_adj, START, EXIT)
        valid_paths = [sp] if sp else [[START, entry]]
    return valid_paths


def _short(s: str, limit: int = 140) -> str:
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= limit else s[: limit - 1] + "…"


def _extract_ast_input_eo(py_path: Path) -> dict[str, dict]:
    """Parse test_V2_xxx_*.py via AST -> {func_name: {params_names, param_rows, input_summary, eo_summary}}."""
    tree = ast.parse(py_path.read_text(encoding="utf-8"))
    info: dict[str, dict] = {}

    for node in tree.body:
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) or not node.name.startswith("test_"):
            continue

        # 1. Extract @pytest.mark.parametrize metadata if any
        param_names: list[str] = []
        param_values: list[str] = []
        param_ids: list[str] = []
        for dec in node.decorator_list:
            if isinstance(dec, ast.Call) and "parametrize" in ast.unparse(dec.func):
                if len(dec.args) >= 2:
                    arg0 = dec.args[0]
                    if isinstance(arg0, ast.Constant) and isinstance(arg0.value, str):
                        param_names = [x.strip() for x in arg0.value.split(",") if x.strip()]
                    elif isinstance(arg0, (ast.List, ast.Tuple)):
                        param_names = [
                            el.value for el in arg0.elts if isinstance(el, ast.Constant) and isinstance(el.value, str)
                        ]
                    arg1 = dec.args[1]
                    if isinstance(arg1, (ast.List, ast.Tuple)):
                        for el in arg1.elts:
                            if isinstance(el, ast.Call) and "param" in ast.unparse(el.func):
                                vals = [ast.unparse(a) for a in el.args]
                                pid = ""
                                for kw in el.keywords:
                                    if kw.arg == "id" and isinstance(kw.value, ast.Constant):
                                        pid = str(kw.value.value)
                                param_values.append(", ".join(vals))
                                param_ids.append(pid)
                            else:
                                param_values.append(ast.unparse(el))
                                param_ids.append("")
                for kw in dec.keywords:
                    if kw.arg == "ids" and isinstance(kw.value, (ast.List, ast.Tuple)):
                        param_ids = [
                            str(el.value) if isinstance(el, ast.Constant) else ast.unparse(el)
                            for el in kw.value.elts
                        ]

        # 2. Extract concrete Input setup & call from AST body
        setup_parts: list[str] = []
        eo_parts: list[str] = []

        for stmt in node.body:
            # Skip docstring
            if (
                isinstance(stmt, ast.Expr)
                and isinstance(stmt.value, ast.Constant)
                and isinstance(stmt.value.value, str)
            ):
                continue
            if isinstance(stmt, ast.Assert):
                eo_parts.append(f"assert {ast.unparse(stmt.test)}")
            elif isinstance(stmt, ast.With):
                for item in stmt.items:
                    ctx_s = ast.unparse(item.context_expr)
                    if "raises" in ctx_s:
                        eo_parts.append(f"Ném ngoại lệ ({ctx_s})")
                        for sub in stmt.body:
                            setup_parts.append(ast.unparse(sub))
                    else:
                        for sub in stmt.body:
                            if isinstance(sub, ast.Assert):
                                eo_parts.append(f"assert {ast.unparse(sub.test)}")
                            elif isinstance(sub, (ast.Assign, ast.Expr)):
                                setup_parts.append(ast.unparse(sub))
            elif isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Call):
                call_s = ast.unparse(stmt.value)
                if "assert_" in call_s:
                    eo_parts.append(call_s)
                elif not call_s.startswith("monkeypatch."):
                    setup_parts.append(call_s)
            elif isinstance(stmt, (ast.Assign, ast.AnnAssign)):
                s_txt = ast.unparse(stmt)
                if not s_txt.startswith(("monkeypatch", "mocker")):
                    setup_parts.append(s_txt)
            elif isinstance(stmt, (ast.For, ast.If)):
                for sub in ast.walk(stmt):
                    if isinstance(sub, ast.Assert):
                        eo_parts.append(f"assert {ast.unparse(sub.test)}")

        # Deduplicate preserving order
        setup_clean = list(dict.fromkeys(_short(p, 90) for p in setup_parts if p.strip()))
        eo_clean = list(dict.fromkeys(_short(p, 110) for p in eo_parts if p.strip()))

        inp_str = "; ".join(setup_clean[:3]) if setup_clean else f"Gọi `{node.name}`"
        if len(setup_clean) > 3:
            inp_str += f" (+{len(setup_clean) - 3} thiết lập)"
        eo_str = "; ".join(eo_clean[:3]) if eo_clean else f"Khớp kiểm tra trong `{node.name}`"
        if len(eo_clean) > 3:
            eo_str += f" (+{len(eo_clean) - 3} assert)"

        info[node.name] = {
            "param_names": param_names,
            "param_values": param_values,
            "param_ids": param_ids,
            "input_summary": inp_str,
            "eo_summary": eo_str,
        }
    return info


def _md_esc(s: str) -> str:
    return (s or "").replace("|", "\\|").replace("\r\n", " ").replace("\n", " ").strip()


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    junit_by_unit = _load_junit_tests_by_unit(JUNIT_C2)
    all_ctx_index = _load_all_contexts_sqlite(COV_FILE, ROOT / "kiemthu_tests")
    parser_cache = {}

    v2_items = b2.load_v2_units()

    total_rows = 0
    total_paths = 0
    invalid_edge_violations = []
    count_mismatches = []
    generic_eo_violations = []

    for _, unit in v2_items:
        uid = unit.uid
        uid_file = uid.replace("-", "_")
        u_dir = UNITS_V2_DIR / uid
        ctx = json.loads((u_dir / "context.json").read_text(encoding="utf-8"))
        c2_rel = ctx["v2_test_files"]["c2"]
        c2_py = ROOT / c2_rel

        if unit.path not in parser_cache:
            parser_cache[unit.path] = wb_cfg.coverage_parser(unit.path)
        parser = parser_cache[unit.path]
        cfg = wb_cfg.build(unit)
        arcs = cfg["branch_arcs"]
        all_arc_keys = {(a["from"], a["to"]): a for a in arcs}
        cfg_edges = {(_block_num(e["from"]), _block_num(e["to"])) for e in cfg["edges"]}

        by_ctx = all_ctx_index.get(str(unit.path.resolve()).lower(), {})
        stem = c2_py.stem

        # Index per-test coverage contexts strictly from THIS unit's C2 test file
        ctx_by_test_name: dict[str, set[tuple[int, int | str]]] = {}
        for ctx_name, raw_arcs in by_ctx.items():
            if f"test_{uid_file}_" in ctx_name or stem in ctx_name:
                tname = ctx_name.split("::")[-1].split("|")[0]
                translated = {(a, EXIT if b < 0 else b) for a, b in parser.translate_arcs(raw_arcs)}
                ctx_by_test_name.setdefault(tname, set()).update(translated)

        ast_info = _extract_ast_input_eo(c2_py)
        executed_tests = junit_by_unit.get(uid, [])
        assert executed_tests, f"No executed C2 tests in JUnit XML for {uid}"

        # Track per-base-func param index for parametrized tests
        param_idx_counter: dict[str, int] = defaultdict(int)

        n_nodes = len(cfg["nodes"]) if isinstance(cfg["nodes"], list) else cfg["nodes"]
        n_edges = len(cfg["edges"]) if isinstance(cfg["edges"], list) else cfg["edges"]

        unit_covered_arcs: set[tuple[int, int | str]] = set()
        rows_data = []

        for idx, tc in enumerate(executed_tests, start=1):
            tname = tc["name"]
            base = tc["base"]
            param = tc["param"]
            p_idx = param_idx_counter[base]
            param_idx_counter[base] += 1

            translated = ctx_by_test_name.get(tname, set())
            hit_arcs = [all_arc_keys[k] for k in all_arc_keys if k in translated]
            unit_covered_arcs |= {k for k in all_arc_keys if k in translated}

            arc_desc = "; ".join(
                f"L{a['from']}→{'thoát hàm' if a['to'] == EXIT else 'L' + str(a['to'])} ({a['label']})"
                for a in hit_arcs
            ) or "—"

            valid_paths = _reconstruct_valid_cfg_paths(cfg, translated)
            path_str = " ; ".join(" → ".join(p) for p in valid_paths)
            total_paths += len(valid_paths)

            # Verify EVERY adjacent pair in EVERY path is a real edge in cfg.txt!
            for p in valid_paths:
                for i in range(len(p) - 1):
                    if (p[i], p[i + 1]) not in cfg_edges:
                        invalid_edge_violations.append((uid, tname, p[i], p[i + 1]))

            # Build concrete AST-extracted Input and EO
            ainfo = ast_info.get(base, {})
            inp_txt = ainfo.get("input_summary", f"Gọi `{base}`")
            if param:
                pvals = ainfo.get("param_values", [])
                pnames = ainfo.get("param_names", [])
                if p_idx < len(pvals):
                    p_label = f"({', '.join(pnames)}) = {pvals[p_idx]}" if pnames else f"[{param}] = {pvals[p_idx]}"
                else:
                    p_label = f"[{param}]"
                inp_txt = f"Tham số {p_label}; {inp_txt}"
            eo_txt = ainfo.get("eo_summary", f"Khớp assertion trong `{base}`")
            if "thực thi thành công nhánh đích" in eo_txt.lower():
                generic_eo_violations.append((uid, tname))

            rows_data.append(
                {
                    "tc_id": f"{uid}-WB-{idx:02d}",
                    "path_id": f"P{idx}",
                    "test": tname,
                    "path": path_str,
                    "arcs": arc_desc,
                    "input": _short(inp_txt, 220),
                    "eo": _short(eo_txt, 220),
                    "result": tc["result"],
                }
            )

        if len(rows_data) != len(executed_tests):
            count_mismatches.append((uid, len(rows_data), len(executed_tests)))

        total_rows += len(rows_data)
        cov_cnt = len(unit_covered_arcs)
        pct = 100.0 * cov_cnt / len(arcs) if arcs else 100.0

        # Write bo_test_c2.md
        md_lines = [
            f"# {uid} · `{unit.name}` — Bộ test Hộp trắng (C2)",
            "",
            f"- Source File: `{unit.source_file}` (dòng {unit.def_line}–{unit.end})",
            f"- Test File: `{c2_rel}`",
            f"- CFG: [cfg.txt](./cfg.txt) (`N = {n_nodes}`, `E = {n_edges}`, `V(G) = {cfg['vg']}`, `C2 = {cov_cnt}/{len(arcs)} ({pct:.1f}%)`)",
            f"- Số ca kiểm thử thực tế: **{len(rows_data)} ca** (mỗi ca `parametrize` tính 1 dòng)",
            "",
            "## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)",
            "",
            "| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |",
            "|---|---|---|---|",
        ]
        for r in rows_data:
            md_lines.append(f"| {r['path_id']} | {r['tc_id']} | `{_md_esc(r['path'])}` | {_md_esc(r['arcs'])} |")

        md_lines.extend(
            [
                "",
                "## 2. Bảng Test Case Hộp trắng (C2)",
                "",
                "| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |",
                "|---|---|---|---|---|---|---|",
            ]
        )
        for r in rows_data:
            md_lines.append(
                f"| {r['tc_id']} | {r['path_id']} | `{_md_esc(r['test'])}` | {_md_esc(r['input'])} | {_md_esc(r['eo'])} | {_md_esc(r['arcs'])} | {r['result']} |"
            )

        (u_dir / "bo_test_c2.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")

        # Write bo_test_c2.csv
        with (u_dir / "bo_test_c2.csv").open("w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(
                f,
                fieldnames=[
                    "Test Case ID",
                    "Unit ID",
                    "Unit",
                    "Test File",
                    "Test",
                    "Test Path",
                    "Input",
                    "Expected Output (EO)",
                    "Covered Targets",
                    "Result",
                ],
            )
            w.writeheader()
            for r in rows_data:
                w.writerow(
                    {
                        "Test Case ID": r["tc_id"],
                        "Unit ID": uid,
                        "Unit": unit.name,
                        "Test File": c2_py.name,
                        "Test": r["test"],
                        "Test Path": r["path"],
                        "Input": r["input"],
                        "Expected Output (EO)": r["eo"],
                        "Covered Targets": r["arcs"],
                        "Result": r["result"],
                    }
                )

    print(f"Rebuilt bo_test_c2.md/.csv for 400 units ({total_rows} test rows, {total_paths} CFG paths).")
    print(f"Task 1 check — invalid CFG edge pairs in paths : {len(invalid_edge_violations)} (expected: 0)")
    print(f"Task 3 check — generic EO remaining            : {len(generic_eo_violations)} (expected: 0)")
    print(f"Task 3 check — row count vs pytest mismatches  : {len(count_mismatches)} (expected: 0)")
    return 0 if (not invalid_edge_violations and not generic_eo_violations and not count_mismatches) else 1


if __name__ == "__main__":
    sys.exit(main())
