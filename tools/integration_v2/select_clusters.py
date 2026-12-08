#!/usr/bin/env python3
"""Select 4 representative 3-level integration clusters from the project dependency graph."""

from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path

EXPECTED_CANDIDATE_COUNT = 125
MAX_CLUSTER_MODULES = 12
TARGET_CLUSTER_COUNT = 4
MAX_PAIRWISE_OVERLAP = 2


def load_modules(modules_csv: Path) -> dict[str, dict]:
    modules: dict[str, dict] = {}
    with modules_csv.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            modules[row["module"]] = {
                "module": row["module"],
                "package_l2": row["package_l2"],
                "is_base_module": row["is_base_module"] == "True",
                "has_unit_v2": row["has_unit_v2"] == "True",
                "unit_v2_count": int(row["unit_v2_count"]),
            }
    return modules


def load_edges(edges_csv: Path) -> list[tuple[str, str]]:
    edges: list[tuple[str, str]] = []
    with edges_csv.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            edges.append((row["source_module"], row["target_module"]))
    return edges


def load_call_counts(calls_csv: Path) -> dict[tuple[str, str], int]:
    counts: dict[tuple[str, str], int] = defaultdict(int)
    with calls_csv.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            counts[(row["source_module"], row["target_module"])] += 1
    return counts


def build_candidate_trees(
    modules: dict[str, dict], edges: list[tuple[str, str]]
) -> list[dict]:
    """Build 3-level BFS trees (excluding base modules) and filter <= 12 modules."""
    base_mods = {m for m, info in modules.items() if info["is_base_module"]}
    adj: dict[str, set[str]] = defaultdict(set)
    for src, tgt in edges:
        adj[src].add(tgt)

    candidates: list[dict] = []
    for root in sorted(modules):
        if root in base_mods:
            continue

        levels: dict[int, list[str]] = {0: [root], 1: [], 2: []}
        level_of: dict[str, int] = {root: 0}

        for depth in (0, 1):
            nxt = sorted(
                {
                    nb
                    for u in levels[depth]
                    for nb in adj[u]
                    if nb not in base_mods and nb not in level_of
                }
            )
            levels[depth + 1] = nxt
            for nb in nxt:
                level_of[nb] = depth + 1

        if not levels[1] or not levels[2]:
            continue
        if len(level_of) > MAX_CLUSTER_MODULES:
            continue

        all_mods = sorted(level_of)
        v2_count = sum(1 for m in all_mods if modules[m]["has_unit_v2"])

        tree_edges: list[tuple[str, str]] = []
        back_or_same_edges: list[tuple[str, str]] = []
        for u in all_mods:
            for v in sorted(adj[u]):
                if v in level_of:
                    if level_of[u] < level_of[v]:
                        tree_edges.append((u, v))
                    else:
                        back_or_same_edges.append((u, v))

        candidates.append(
            {
                "root_module": root,
                "root_pkg": modules[root]["package_l2"],
                "module_count": len(all_mods),
                "unit_v2_module_count": v2_count,
                "level0_modules": levels[0],
                "level1_modules": levels[1],
                "level2_modules": levels[2],
                "all_modules": all_mods,
                "module_set": set(all_mods),
                "tree_edges": tree_edges,
                "back_edges": back_or_same_edges,
            }
        )

    candidates.sort(
        key=lambda c: (
            -c["unit_v2_module_count"],
            c["module_count"],
            c["root_module"],
        )
    )
    for idx, cand in enumerate(candidates, start=1):
        cand["rank"] = idx
    return candidates


def select_clusters(
    candidates: list[dict], call_counts: dict[tuple[str, str], int]
) -> tuple[list[dict], list[dict]]:
    """Greedily pick 4 clusters with distinct root packages and overlap <= 2."""
    selected: list[dict] = []
    skipped_top: list[dict] = []

    for cand in candidates:
        cand["selected"] = False
        cand["cluster_id"] = ""
        cand["skip_reason"] = ""

        if len(selected) >= TARGET_CLUSTER_COUNT:
            continue

        reasons: list[str] = []
        matching_pkg = [
            s["cluster_id"] for s in selected if s["root_pkg"] == cand["root_pkg"]
        ]
        if matching_pkg:
            reasons.append(
                f"Trùng package cấp 2 '{cand['root_pkg']}' với {', '.join(matching_pkg)}"
            )

        high_overlaps = []
        for s in selected:
            overlap = sorted(cand["module_set"] & s["module_set"])
            if len(overlap) > MAX_PAIRWISE_OVERLAP:
                high_overlaps.append(
                    f"{s['cluster_id']} ({len(overlap)} module chung: {', '.join(overlap)})"
                )
        if high_overlaps:
            reasons.append(
                f"Dùng chung > {MAX_PAIRWISE_OVERLAP} module với " + "; ".join(high_overlaps)
            )

        if reasons:
            cand["skip_reason"] = " | ".join(reasons)
            skipped_top.append(
                {
                    "rank": cand["rank"],
                    "root_module": cand["root_module"],
                    "root_pkg": cand["root_pkg"],
                    "module_count": cand["module_count"],
                    "unit_v2_module_count": cand["unit_v2_module_count"],
                    "skip_reason": cand["skip_reason"],
                }
            )
            continue

        cluster_id = f"C{len(selected) + 1}"
        cand["selected"] = True
        cand["cluster_id"] = cluster_id

        tree_call_count = sum(call_counts[e] for e in cand["tree_edges"])
        back_call_count = sum(call_counts[e] for e in cand["back_edges"])
        cand["tree_call_count"] = tree_call_count
        cand["back_call_count"] = back_call_count
        selected.append(cand)

    return selected, skipped_top


def write_csv(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, default=Path("integration_v2"))
    args = parser.parse_args()

    graph_dir = args.out_dir / "do_thi"
    modules = load_modules(graph_dir / "modules.csv")
    edges = load_edges(graph_dir / "canh_import.csv")
    call_counts = load_call_counts(graph_dir / "loi_goi_cho_noi.csv")

    candidates = build_candidate_trees(modules, edges)
    selected, skipped_top = select_clusters(candidates, call_counts)

    selected_rows = [
        {
            "cluster_id": c["cluster_id"],
            "rank": c["rank"],
            "root_module": c["root_module"],
            "root_pkg": c["root_pkg"],
            "module_count": c["module_count"],
            "unit_v2_module_count": c["unit_v2_module_count"],
            "level0_count": len(c["level0_modules"]),
            "level1_count": len(c["level1_modules"]),
            "level2_count": len(c["level2_modules"]),
            "level0_modules": ";".join(c["level0_modules"]),
            "level1_modules": ";".join(c["level1_modules"]),
            "level2_modules": ";".join(c["level2_modules"]),
            "tree_edge_count": len(c["tree_edges"]),
            "back_edge_count": len(c["back_edges"]),
            "tree_edges": ";".join(f"{u}->{v}" for u, v in c["tree_edges"]),
            "back_edges": ";".join(f"{u}->{v}" for u, v in c["back_edges"]),
            "interface_call_count": c["tree_call_count"],
        }
        for c in selected
    ]
    write_csv(
        args.out_dir / "cum_tich_hop.csv",
        [
            "cluster_id",
            "rank",
            "root_module",
            "root_pkg",
            "module_count",
            "unit_v2_module_count",
            "level0_count",
            "level1_count",
            "level2_count",
            "level0_modules",
            "level1_modules",
            "level2_modules",
            "tree_edge_count",
            "back_edge_count",
            "tree_edges",
            "back_edges",
            "interface_call_count",
        ],
        selected_rows,
    )

    candidate_rows = [
        {
            "rank": c["rank"],
            "root_module": c["root_module"],
            "root_pkg": c["root_pkg"],
            "module_count": c["module_count"],
            "unit_v2_module_count": c["unit_v2_module_count"],
            "level0_count": len(c["level0_modules"]),
            "level1_count": len(c["level1_modules"]),
            "level2_count": len(c["level2_modules"]),
            "selected": c["selected"],
            "cluster_id": c["cluster_id"],
            "skip_reason": c["skip_reason"],
            "modules": ";".join(c["all_modules"]),
        }
        for c in candidates
    ]
    write_csv(
        graph_dir / "cum_ung_vien.csv",
        [
            "rank",
            "root_module",
            "root_pkg",
            "module_count",
            "unit_v2_module_count",
            "level0_count",
            "level1_count",
            "level2_count",
            "selected",
            "cluster_id",
            "skip_reason",
            "modules",
        ],
        candidate_rows,
    )

    pairwise_overlaps = []
    for i in range(len(selected)):
        for j in range(i + 1, len(selected)):
            a, b = selected[i], selected[j]
            shared = sorted(a["module_set"] & b["module_set"])
            pairwise_overlaps.append(
                {
                    "cluster_a": a["cluster_id"],
                    "cluster_b": b["cluster_id"],
                    "overlap_count": len(shared),
                    "shared_modules": shared,
                }
            )

    summary_path = args.out_dir / "summary.json"
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    summary["cluster_selection"] = {
        "rules": {
            "max_depth_levels": 3,
            "require_all_3_levels": True,
            "max_modules_per_cluster": MAX_CLUSTER_MODULES,
            "exclude_base_modules": True,
            "ranking_key": "(-unit_v2_module_count, module_count, root_module)",
            "target_cluster_count": TARGET_CLUSTER_COUNT,
            "distinct_root_packages": True,
            "max_pairwise_module_overlap": MAX_PAIRWISE_OVERLAP,
        },
        "candidate_count_check": {
            "expected": EXPECTED_CANDIDATE_COUNT,
            "measured": len(candidates),
            "match": len(candidates) == EXPECTED_CANDIDATE_COUNT,
        },
        "selected_clusters": [
            {
                "cluster_id": c["cluster_id"],
                "rank": c["rank"],
                "root_module": c["root_module"],
                "root_pkg": c["root_pkg"],
                "module_count": c["module_count"],
                "unit_v2_module_count": c["unit_v2_module_count"],
                "level_counts": {
                    "level0": len(c["level0_modules"]),
                    "level1": len(c["level1_modules"]),
                    "level2": len(c["level2_modules"]),
                },
                "levels": {
                    "level0": c["level0_modules"],
                    "level1": c["level1_modules"],
                    "level2": c["level2_modules"],
                },
                "tree_edges": [
                    {
                        "source": u,
                        "target": v,
                        "interface_call_count": call_counts[(u, v)],
                    }
                    for u, v in c["tree_edges"]
                ],
                "back_or_same_level_edges": [
                    {
                        "source": u,
                        "target": v,
                        "interface_call_count": call_counts[(u, v)],
                    }
                    for u, v in c["back_edges"]
                ],
                "tree_interface_call_count": c["tree_call_count"],
                "back_edge_interface_call_count": c["back_call_count"],
            }
            for c in selected
        ],
        "pairwise_overlaps": pairwise_overlaps,
        "skipped_top_candidates": skipped_top,
    }
    summary_path.write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    print(
        f"Candidates: {len(candidates)} (match={len(candidates) == EXPECTED_CANDIDATE_COUNT}). "
        f"Selected {len(selected)} clusters:"
    )
    for c in selected:
        print(
            f"  {c['cluster_id']} (#{c['rank']}): {c['root_module']} "
            f"[{c['root_pkg']}] mods={c['module_count']} v2={c['unit_v2_module_count']} "
            f"lv={len(c['level0_modules'])}/{len(c['level1_modules'])}/{len(c['level2_modules'])} "
            f"tree_edges={len(c['tree_edges'])} back_edges={len(c['back_edges'])} "
            f"calls={c['tree_call_count']}"
        )


if __name__ == "__main__":
    main()
