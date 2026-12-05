"""Build a control-flow graph (CFG) for each sampled unit.

Edges are the static line-to-line arcs computed by coverage.py's own parser,
i.e. exactly the arcs that ``coverage run --branch`` measures.  Consecutive
straight-line statements are merged into basic blocks.  Branch arcs leaving
an ``if``/``while``/``for``/``match`` line are labelled from the AST.

Output: ``reports/whitebox/data/cfg_400.json``.
"""

import ast
import json
from collections import defaultdict
from functools import lru_cache

import coverage
from coverage.misc import join_regex
from coverage.parser import PythonParser

from wb_units import ROOT, load_units, parse_file

OUT = ROOT / "reports" / "whitebox" / "data" / "cfg_400.json"
START, EXIT = "START", "EXIT"


@lru_cache(maxsize=None)
def coverage_config():
    """Read the project's [tool.coverage] settings (exclusions, no-branch)."""
    cov = coverage.Coverage(config_file=str(ROOT / "pyproject.toml"))
    return join_regex(cov.config.exclude_list), join_regex(cov.config.partial_list)


@lru_cache(maxsize=None)
def coverage_parser(path):
    exclude, _ = coverage_config()
    parser = PythonParser(filename=str(path), exclude=exclude)
    parser.parse_source()
    parser.arcs()  # also fills the ``with`` jump fixers used by translate_arcs
    return parser


def no_branch_lines(parser):
    _, partial = coverage_config()
    return parser.lines_matching(partial) if partial else set()


def statement_nodes(unit):
    """Map first line of each statement inside the unit to its AST node."""
    nodes = {}
    for node in ast.walk(unit.node):
        if isinstance(node, ast.stmt) and node is not unit.node:
            nodes.setdefault(node.lineno, node)
        elif isinstance(node, ast.match_case):
            nodes.setdefault(node.pattern.lineno, node)
    return nodes


def first_body_line(parser, body):
    for stmt in body:
        if (
            isinstance(stmt, ast.Expr)
            and isinstance(stmt.value, ast.Constant)
            and isinstance(stmt.value.value, str)
        ):
            continue  # docstrings are not statements for coverage.py
        return parser.first_line(stmt.lineno)
    return None


def arc_label(parser, node, target):
    """Human readable label of the arc from a decision statement to target."""
    if isinstance(node, (ast.If, ast.While)):
        if target == first_body_line(parser, node.body):
            return "Đúng"
        return "Sai"
    if isinstance(node, (ast.For, ast.AsyncFor)):
        if target == first_body_line(parser, node.body):
            return "lặp"
        return "thoát vòng lặp"
    if isinstance(node, ast.match_case):
        if target == first_body_line(parser, node.body):
            return "khớp"
        return "không khớp"
    return None


def build(unit):
    parser = coverage_parser(unit.path)
    lo, hi = unit.def_line, unit.end
    arcs = set()
    excluded = parser.excluded  # e.g. ``# pragma: no cover`` lines
    for a, b in parser.arcs():
        if a in excluded or abs(b) in excluded:
            continue
        if a <= lo or a > hi:
            continue  # arcs of the enclosing scope (def line, decorators)
        if b > 0 and not lo < b <= hi:
            continue
        arcs.add((a, EXIT if b < 0 else b))
    entry = first_body_line(parser, unit.node.body)
    if entry is not None:
        arcs.add((START, entry))

    succ, pred = defaultdict(set), defaultdict(set)
    for a, b in arcs:
        succ[a].add(b)
        pred[b].add(a)
    lines = sorted({x for arc in arcs for x in arc if isinstance(x, int)})

    stmts = statement_nodes(unit)
    branch_arcs = []
    skip = no_branch_lines(parser)
    for line in lines:
        if len(succ[line]) < 2 or line in skip:
            continue
        node = stmts.get(line)
        for target in sorted(succ[line], key=lambda t: (t == EXIT, str(t))):
            label = arc_label(parser, node, target) if node else None
            branch_arcs.append(
                {
                    "from": line,
                    "to": target,
                    "label": label or (
                        "thoát hàm" if target == EXIT else f"tới dòng {target}"
                    ),
                    "kind": type(node).__name__ if node else "?",
                }
            )

    # merge straight-line chains into basic blocks
    block_of, blocks = {}, []
    for line in [START] + lines + [EXIT]:
        if line in block_of:
            continue
        chain = [line]
        cur = line
        while (
            cur not in (START, EXIT)
            and len(succ[cur]) == 1
            and (nxt := next(iter(succ[cur]))) not in (START, EXIT)
            and len(pred[nxt]) == 1
            and nxt not in block_of
            and nxt != line
        ):
            chain.append(nxt)
            cur = nxt
        bid = f"B{len(blocks)}" if line not in (START, EXIT) else line
        for item in chain:
            block_of[item] = bid
        blocks.append({"id": bid, "lines": chain})
    edges = set()
    for a, b in arcs:
        ba, bb = block_of[a], block_of[b]
        # arcs inside a merged chain disappear; a back-edge to the head of the
        # same block (one-block loop) is kept as a self loop
        if ba != bb or b == blocks_first(blocks, ba):
            edges.add((ba, bb, a, b))
    edge_list = []
    labels = {(arc["from"], arc["to"]): arc["label"] for arc in branch_arcs}
    for ba, bb, a, b in sorted(edges, key=str):
        edge_list.append({"from": ba, "to": bb, "label": labels.get((a, b), "")})
    used = {e["from"] for e in edge_list} | {e["to"] for e in edge_list}
    blocks = [b for b in blocks if b["id"] in used or b["id"] in (START, EXIT)]
    n, e = len(blocks), len(edge_list)
    p = components([b["id"] for b in blocks], edge_list)
    return {
        "uid": unit.uid,
        "name": unit.name,
        "file": unit.short_file,
        "def_line": unit.def_line,
        "end": unit.end,
        "cc": unit.cc,
        "blocks": blocks,
        "edges": edge_list,
        "branch_lines": sorted({arc["from"] for arc in branch_arcs}),
        "branch_arcs": branch_arcs,
        "nodes": n,
        "edge_count": e,
        "components": p,
        "vg_formula": e - n + 2 * p,
        # V(G) = decisions + 1; equals E - N + 2 when the graph is connected
        "vg": sum(
            max(0, sum(1 for x in edge_list if x["from"] == b["id"]) - 1)
            for b in blocks
        )
        + 1,
    }


def components(ids, edges):
    """Number of weakly connected components (P in V(G) = E - N + 2P)."""
    parent = {i: i for i in ids}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for edge in edges:
        parent[find(edge["from"])] = find(edge["to"])
    return len({find(i) for i in ids})


def blocks_first(blocks, bid):
    for block in blocks:
        if block["id"] == bid:
            return block["lines"][0]
    return None


def main():
    units = load_units()
    result = [build(unit) for unit in units]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    no_branch = sum(1 for r in result if not r["branch_arcs"])
    print(
        f"{len(result)} CFGs; {sum(len(r['branch_arcs']) for r in result)} branch arcs; "
        f"{no_branch} units without branch arcs -> {OUT}"
    )


if __name__ == "__main__":
    main()
