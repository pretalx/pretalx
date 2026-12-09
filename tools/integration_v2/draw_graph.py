#!/usr/bin/env python3
"""Generate 3-level dependency visualizations (SVG + offline HTML) and cluster PNGs for Step I2."""

from __future__ import annotations

import argparse
import csv
import html
import json
import math
import shutil
import subprocess
from collections import defaultdict
from pathlib import Path

# 17-color distinct palette for pretalx level-2 packages (no external deps)
PACKAGE_PALETTE = [
    "#2563eb",  # blue
    "#dc2626",  # red
    "#059669",  # emerald
    "#d97706",  # amber
    "#7c3aed",  # violet
    "#0891b2",  # cyan
    "#db2777",  # pink
    "#65a30d",  # lime
    "#ea580c",  # orange
    "#4f46e5",  # indigo
    "#0d9488",  # teal
    "#9333ea",  # purple
    "#be123c",  # rose
    "#0284c7",  # sky
    "#b45309",  # yellow-brown
    "#475569",  # slate
    "#334155",  # dark slate
]


def load_graph_data(out_dir: Path) -> dict:
    graph_dir = out_dir / "do_thi"
    with (graph_dir / "modules.csv").open(encoding="utf-8", newline="") as f:
        modules = list(csv.DictReader(f))
    with (graph_dir / "canh_import.csv").open(encoding="utf-8", newline="") as f:
        edges = list(csv.DictReader(f))
    with (graph_dir / "loi_goi_cho_noi.csv").open(encoding="utf-8", newline="") as f:
        calls = list(csv.DictReader(f))
    summary = json.loads((out_dir / "summary.json").read_text(encoding="utf-8"))
    return {
        "modules": modules,
        "edges": edges,
        "calls": calls,
        "summary": summary,
    }


def assign_package_colors(packages: list[str]) -> dict[str, str]:
    # Put largest / core packages on clearest distinct hues first
    preferred_order = [
        "common",
        "submission",
        "orga",
        "event",
        "person",
        "schedule",
        "mail",
        "api",
        "cfp",
        "agenda",
        "celery_app",
        "settings",
        "urls",
        "wsgi",
        "__main__",
        "__init__",
        "_build",
    ]
    ordered = [p for p in preferred_order if p in packages] + [
        p for p in sorted(packages) if p not in preferred_order
    ]
    return {pkg: PACKAGE_PALETTE[i % len(PACKAGE_PALETTE)] for i, pkg in enumerate(ordered)}


def draw_package_svg(data: dict, pkg_colors: dict[str, str], dest: Path) -> None:
    """Level 1: Project-wide package dependency graph (17 packages, 86 cross-pkg edges)."""
    modules = data["modules"]
    edges = data["edges"]
    summary = data["summary"]

    pkg_mod_count: dict[str, int] = defaultdict(int)
    pkg_v2_count: dict[str, int] = defaultdict(int)
    for m in modules:
        pkg = m["package_l2"]
        pkg_mod_count[pkg] += 1
        if m["has_unit_v2"] == "True":
            pkg_v2_count[pkg] += 1

    pkg_edge_weights: dict[tuple[str, str], int] = defaultdict(int)
    pkg_in: dict[str, int] = defaultdict(int)
    pkg_out: dict[str, int] = defaultdict(int)
    for e in edges:
        sp, tp = e["source_pkg"], e["target_pkg"]
        if sp != tp:
            pkg_edge_weights[(sp, tp)] += 1
    for sp, tp in pkg_edge_weights:
        pkg_out[sp] += 1
        pkg_in[tp] += 1

    # Order packages on a circle by total degree / connectivity so hubs sit nicely separated
    all_pkgs = sorted(
        pkg_mod_count.keys(),
        key=lambda p: (-pkg_mod_count[p], p),
    )
    # Interleave high-degree and low-degree around the circle to spread dense chords
    arranged: list[str] = []
    left, right = 0, len(all_pkgs) - 1
    toggle = True
    while left <= right:
        if toggle:
            arranged.append(all_pkgs[left])
            left += 1
        else:
            arranged.append(all_pkgs[right])
            right -= 1
        toggle = not toggle

    W, H = 1480, 1080
    cx, cy = 700, 540
    rx, ry = 500, 395
    pos: dict[str, tuple[float, float]] = {}
    node_r: dict[str, float] = {}
    for i, pkg in enumerate(arranged):
        angle = -math.pi / 2 + (2 * math.pi * i) / len(arranged)
        pos[pkg] = (cx + rx * math.cos(angle), cy + ry * math.sin(angle))
        node_r[pkg] = 18 + min(26, math.sqrt(pkg_mod_count[pkg]) * 2.7)

    max_w = max(pkg_edge_weights.values()) if pkg_edge_weights else 1

    parts: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Segoe UI, Arial, sans-serif">',
        '<defs>',
        '<marker id="arrow-pkg" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">',
        '<path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#475569"/>',
        '</marker>',
        '<marker id="arrow-pkg-bi" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">',
        '<path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#b45309"/>',
        '</marker>',
        '</defs>',
        f'<rect width="{W}" height="{H}" fill="#f8fafc"/>',
        '<text x="36" y="42" font-size="22" font-weight="700" fill="#0f172a">Đồ thị phụ thuộc mức Package cấp 2 — pretalx</text>',
        f'<text x="36" y="68" font-size="13" fill="#475569">{summary["metrics"]["package_l2_count"]} packages · '
        f'{summary["metrics"]["package_edge_count"]} cạnh có hướng giữa package ({summary["metrics"]["bidirectional_package_pair_count"]} cặp hai chiều) · '
        f'Độ dày cạnh tỉ lệ với số cạnh import giữa module</text>',
    ]

    # Draw edges (thinner first, heaviest on top)
    for (sp, tp), w in sorted(pkg_edge_weights.items(), key=lambda kv: (kv[1], kv[0])):
        x1, y1 = pos[sp]
        x2, y2 = pos[tp]
        dx, dy = x2 - x1, y2 - y1
        dist = math.hypot(dx, dy) or 1.0
        ux, uy = dx / dist, dy / dist
        px, py = -uy, ux  # perpendicular

        is_bidir = (tp, sp) in pkg_edge_weights
        # Pull toward center slightly for long chords, plus offset if bidirectional
        curve_offset = 24.0 if is_bidir else 14.0
        mx = (x1 + x2) / 2 + px * curve_offset
        my = (y1 + y2) / 2 + py * curve_offset

        # Trim start & end at node circles along tangent toward control point
        sx_dir, sy_dir = mx - x1, my - y1
        s_len = math.hypot(sx_dir, sy_dir) or 1.0
        ex_dir, ey_dir = x2 - mx, y2 - my
        e_len = math.hypot(ex_dir, ey_dir) or 1.0

        sx = x1 + (sx_dir / s_len) * (node_r[sp] + 2)
        sy = y1 + (sy_dir / s_len) * (node_r[sp] + 2)
        ex = x2 - (ex_dir / e_len) * (node_r[tp] + 6)
        ey = y2 - (ey_dir / e_len) * (node_r[tp] + 6)

        stroke_w = 0.9 + 5.5 * math.sqrt(w / max_w)
        color = "#d97706" if is_bidir else "#64748b"
        opacity = 0.42 + 0.45 * (w / max_w)
        marker = "url(#arrow-pkg-bi)" if is_bidir else "url(#arrow-pkg)"

        parts.append(
            f'<path d="M {sx:.1f} {sy:.1f} Q {mx:.1f} {my:.1f} {ex:.1f} {ey:.1f}" '
            f'fill="none" stroke="{color}" stroke-width="{stroke_w:.2f}" '
            f'stroke-opacity="{opacity:.2f}" marker-end="{marker}">'
            f'<title>{html.escape(sp)} → {html.escape(tp)}: {w} import edges</title></path>'
        )

    # Draw nodes
    for pkg in arranged:
        x, y = pos[pkg]
        r = node_r[pkg]
        col = pkg_colors[pkg]
        parts.append(
            f'<g><circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{col}" fill-opacity="0.92" '
            f'stroke="#0f172a" stroke-width="2"/>'
        )
        parts.append(
            f'<text x="{x:.1f}" y="{y + 4:.1f}" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">{pkg_mod_count[pkg]}</text>'
        )
        # Place label slightly outward from center
        ang = math.atan2(y - cy, x - cx)
        lx = x + (r + 14) * math.cos(ang)
        ly = y + (r + 14) * math.sin(ang)
        anchor = "start" if math.cos(ang) > 0.2 else ("end" if math.cos(ang) < -0.2 else "middle")
        ly_adj = ly + (4 if abs(math.sin(ang)) < 0.3 else (10 if math.sin(ang) > 0 else -4))
        parts.append(
            f'<text x="{lx:.1f}" y="{ly_adj:.1f}" text-anchor="{anchor}" font-size="13" font-weight="700" fill="#0f172a">'
            f'{html.escape(pkg)}</text>'
            f'<title>{html.escape(pkg)}: {pkg_mod_count[pkg]} modules, {pkg_v2_count[pkg]} có unit v2, in={pkg_in[pkg]}, out={pkg_out[pkg]}</title></g>'
        )

    # Legend box
    lx, ly = 1170, 90
    parts.extend([
        f'<rect x="{lx}" y="{ly}" width="280" height="230" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>',
        f'<text x="{lx + 16}" y="{ly + 28}" font-size="14" font-weight="700" fill="#0f172a">Chú giải</text>',
        f'<circle cx="{lx + 28}" cy="{ly + 56}" r="11" fill="#2563eb" stroke="#0f172a" stroke-width="1.5"/>',
        f'<text x="{lx + 48}" y="{ly + 60}" font-size="12" fill="#334155">Package cấp 2 (số = số module)</text>',
        f'<line x1="{lx + 16}" y1="{ly + 90}" x2="{lx + 44}" y2="{ly + 90}" stroke="#64748b" stroke-width="2.5" marker-end="url(#arrow-pkg)"/>',
        f'<text x="{lx + 52}" y="{ly + 94}" font-size="12" fill="#334155">Phụ thuộc một chiều</text>',
        f'<line x1="{lx + 16}" y1="{ly + 120}" x2="{lx + 44}" y2="{ly + 120}" stroke="#d97706" stroke-width="2.5" marker-end="url(#arrow-pkg-bi)"/>',
        f'<text x="{lx + 52}" y="{ly + 124}" font-size="12" fill="#334155">Cặp phụ thuộc hai chiều (32 cặp)</text>',
        f'<line x1="{lx + 16}" y1="{ly + 150}" x2="{lx + 44}" y2="{ly + 150}" stroke="#475569" stroke-width="6"/>',
        f'<text x="{lx + 52}" y="{ly + 154}" font-size="12" fill="#334155">Độ dày ~ số import module</text>',
        f'<text x="{lx + 16}" y="{ly + 188}" font-size="12" font-weight="600" fill="#0f172a">Top cặp import nhiều nhất:</text>',
    ])
    top_pairs = sorted(pkg_edge_weights.items(), key=lambda kv: (-kv[1], kv[0]))[:3]
    for idx, ((sp, tp), w) in enumerate(top_pairs):
        parts.append(
            f'<text x="{lx + 16}" y="{ly + 206 + idx * 16}" font-size="11" fill="#475569">'
            f'• {html.escape(sp)} → {html.escape(tp)}: {w}</text>'
        )

    parts.append("</svg>")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text("\n".join(parts), encoding="utf-8")


def compute_module_positions(modules: list[dict]) -> tuple[dict[str, tuple[float, float]], dict[str, tuple[float, float, float]]]:
    """Place 466 modules grouped by their 17 level-2 packages on a structured 2D canvas."""
    by_pkg: dict[str, list[dict]] = defaultdict(list)
    for m in modules:
        by_pkg[m["package_l2"]].append(m)

    # Sort modules inside each package: base modules first, then unit_v2, then name
    for pkg in by_pkg:
        by_pkg[pkg].sort(
            key=lambda m: (
                0 if m["is_base_module"] == "True" else 1,
                0 if m["has_unit_v2"] == "True" else 1,
                -int(m["in_degree"]),
                m["module"],
            )
        )

    # Order packages clockwise by size balanced around the ring
    major_pkgs = sorted([p for p, ms in by_pkg.items() if len(ms) >= 5], key=lambda p: (-len(by_pkg[p]), p))
    minor_pkgs = sorted([p for p, ms in by_pkg.items() if len(ms) < 5], key=lambda p: (-len(by_pkg[p]), p))

    cx, cy = 1100.0, 820.0
    pos: dict[str, tuple[float, float]] = {}
    pkg_centers: dict[str, tuple[float, float, float]] = {}

    # Place major packages on outer ring, minor single-file packages in a neat inner arc
    n_major = len(major_pkgs)
    for i, pkg in enumerate(major_pkgs):
        ms = by_pkg[pkg]
        angle = -math.pi / 2 + (2 * math.pi * i) / n_major
        ring_rx, ring_ry = 820.0, 610.0
        px = cx + ring_rx * math.cos(angle)
        py = cy + ring_ry * math.sin(angle)

        # Spiral / sunflower layout inside the package cluster
        count = len(ms)
        step = 26.0
        max_r = 0.0
        for k, m in enumerate(ms):
            if count == 1:
                mx, my = px, py
            else:
                r = step * math.sqrt(k + 0.6) * 0.92
                theta = k * 2.399963229728653  # golden angle
                mx = px + r * math.cos(theta)
                my = py + r * math.sin(theta)
                max_r = max(max_r, r)
            pos[m["module"]] = (mx, my)
        pkg_centers[pkg] = (px, py, max(44.0, max_r + 28.0))

    # Place minor packages cleanly near center-top/bottom arc
    n_minor = len(minor_pkgs)
    for i, pkg in enumerate(minor_pkgs):
        ms = by_pkg[pkg]
        angle = -math.pi / 2 + (2 * math.pi * i) / max(1, n_minor)
        px = cx + 190.0 * math.cos(angle)
        py = cy + 145.0 * math.sin(angle)
        for k, m in enumerate(ms):
            pos[m["module"]] = (px + (k * 20.0), py)
        pkg_centers[pkg] = (px, py, 34.0)

    return pos, pkg_centers


def draw_module_svg(
    data: dict,
    pkg_colors: dict[str, str],
    pos: dict[str, tuple[float, float]],
    pkg_centers: dict[str, tuple[float, float, float]],
    dest: Path,
) -> None:
    """Level 2: Full project module graph (466 modules, 1,753 edges)."""
    modules = data["modules"]
    edges = data["edges"]
    summary = data["summary"]
    mod_by_name = {m["module"]: m for m in modules}

    W, H = 2200, 1640
    parts: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Segoe UI, Arial, sans-serif">',
        f'<rect width="{W}" height="{H}" fill="#f8fafc"/>',
        '<text x="40" y="48" font-size="26" font-weight="700" fill="#0f172a">Đồ thị phụ thuộc toàn project mức Module — pretalx</text>',
        f'<text x="40" y="76" font-size="14" fill="#475569">{summary["metrics"]["module_count"]} module · '
        f'{summary["metrics"]["import_edge_count"]} cạnh import · '
        f'{summary["metrics"]["base_module_count"]} module nền (viền vàng đậm) · '
        f'{summary["metrics"]["modules_with_unit_v2_count"]} module có unit v2 (chấm trắng giữa tâm)</text>',
    ]

    # Package sector halos
    for pkg, (px, py, rad) in sorted(pkg_centers.items()):
        col = pkg_colors[pkg]
        parts.append(
            f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{rad:.1f}" fill="{col}" fill-opacity="0.06" '
            f'stroke="{col}" stroke-opacity="0.25" stroke-width="1.5" stroke-dasharray="5 4"/>'
        )
        parts.append(
            f'<text x="{px:.1f}" y="{py - rad - 8:.1f}" text-anchor="middle" font-size="14" font-weight="700" fill="{col}">{html.escape(pkg)}</text>'
        )

    # Edges
    for e in edges:
        x1, y1 = pos[e["source_module"]]
        x2, y2 = pos[e["target_module"]]
        col = pkg_colors[e["source_pkg"]]
        is_base_target = e["target_is_base"] == "True"
        opacity = "0.10" if is_base_target else "0.18"
        parts.append(
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{col}" stroke-opacity="{opacity}" stroke-width="0.75"/>'
        )

    # Nodes
    for m in modules:
        name = m["module"]
        x, y = pos[name]
        col = pkg_colors[m["package_l2"]]
        is_base = m["is_base_module"] == "True"
        has_v2 = m["has_unit_v2"] == "True"
        r = 10.5 if is_base else (6.5 if has_v2 else 5.2)
        stroke = "#f59e0b" if is_base else "#0f172a"
        sw = "3.0" if is_base else "1.0"
        parts.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{col}" stroke="{stroke}" stroke-width="{sw}">'
            f'<title>{html.escape(name)} | pkg={html.escape(m["package_l2"])} | in={m["in_degree"]} out={m["out_degree"]} | base={is_base} | v2={m["unit_v2_count"]}</title></circle>'
        )
        if has_v2:
            parts.append(
                f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.2" fill="#ffffff" pointer-events="none"/>'
            )
        if is_base:
            parts.append(
                f'<text x="{x:.1f}" y="{y - 13:.1f}" text-anchor="middle" font-size="10" font-weight="700" fill="#92400e">{html.escape(name)}</text>'
            )

    # Legend
    lx, ly = 1860, 44
    parts.extend([
        f'<rect x="{lx}" y="{ly}" width="305" height="175" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>',
        f'<text x="{lx + 16}" y="{ly + 26}" font-size="14" font-weight="700" fill="#0f172a">Chú giải</text>',
        f'<circle cx="{lx + 28}" cy="{ly + 52}" r="9.5" fill="#2563eb" stroke="#f59e0b" stroke-width="3"/>',
        f'<text x="{lx + 46}" y="{ly + 56}" font-size="12" fill="#334155">Module nền (in_degree ≥ 25)</text>',
        f'<circle cx="{lx + 28}" cy="{ly + 82}" r="6.5" fill="#2563eb" stroke="#0f172a" stroke-width="1"/>',
        f'<circle cx="{lx + 28}" cy="{ly + 82}" r="2.2" fill="#ffffff"/>',
        f'<text x="{lx + 46}" y="{ly + 86}" font-size="12" fill="#334155">Module có unit v2 (175)</text>',
        f'<circle cx="{lx + 28}" cy="{ly + 112}" r="5.2" fill="#2563eb" stroke="#0f172a" stroke-width="1"/>',
        f'<text x="{lx + 46}" y="{ly + 116}" font-size="12" fill="#334155">Module thường khác</text>',
        f'<text x="{lx + 16}" y="{ly + 148}" font-size="11.5" fill="#475569">Màu đỉnh theo 17 package cấp 2.</text>',
        f'<text x="{lx + 16}" y="{ly + 164}" font-size="11.5" fill="#475569">Xem tương tác tại 02_module.html</text>',
    ])

    parts.append("</svg>")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text("\n".join(parts), encoding="utf-8")


def draw_cluster_svg(
    cluster: dict,
    mod_by_name: dict[str, dict],
    pkg_colors: dict[str, str],
    dest: Path,
) -> None:
    """Level 3: Individual integration cluster tree (levels 0/1/2 + assembly step badges)."""
    cid = cluster["cluster_id"]
    root = cluster["root_module"]
    lv0 = cluster["levels"]["level0"]
    lv1 = cluster["levels"]["level1"]
    lv2 = cluster["levels"]["level2"]

    # Assembly step numbering per Section 6.1: level 0 -> level 1 sorted -> level 2 sorted
    step_of: dict[str, int] = {}
    ordered_nodes = [*lv0, *sorted(lv1), *sorted(lv2)]
    for idx, m in enumerate(ordered_nodes):
        step_of[m] = idx

    level_lists = [lv0, sorted(lv1), sorted(lv2)]
    max_cols = max(len(x) for x in level_lists)
    box_w = 220
    box_h = 68
    h_gap = 28
    W = max(1360, 140 + max_cols * (box_w + h_gap))
    H = 740
    level_y = {0: 155.0, 1: 360.0, 2: 565.0}

    node_pos: dict[str, tuple[float, float]] = {}
    for lvl, names in enumerate(level_lists):
        count = len(names)
        total_w = count * box_w + max(0, count - 1) * h_gap
        start_x = (W - total_w) / 2 + box_w / 2
        y = level_y[lvl]
        for i, name in enumerate(names):
            node_pos[name] = (start_x + i * (box_w + h_gap), y)

    parts: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Segoe UI, Arial, sans-serif">',
        '<defs>',
        '<marker id="arrow-tree" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">',
        '<path d="M 0 1 L 9 5 L 0 9 z" fill="#1e293b"/>',
        '</marker>',
        '<marker id="arrow-back" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">',
        '<path d="M 0 1 L 9 5 L 0 9 z" fill="#dc2626"/>',
        '</marker>',
        '</defs>',
        f'<rect width="{W}" height="{H}" fill="#f8fafc"/>',
        f'<text x="36" y="42" font-size="22" font-weight="700" fill="#0f172a">Cụm tích hợp {cid}: {html.escape(root)}</text>',
        f'<text x="36" y="68" font-size="13.5" fill="#475569">Package gốc: {html.escape(cluster["root_pkg"])} · '
        f'{cluster["module_count"]} module ({cluster["unit_v2_module_count"]} có unit v2) · '
        f'Tầng 0/1/2: {len(lv0)}/{len(lv1)}/{len(lv2)} · '
        f'{len(cluster["tree_edges"])} cạnh cây · {len(cluster["back_or_same_level_edges"])} cạnh ngược/cùng tầng · '
        f'{cluster["tree_interface_call_count"]} lời gọi trên cạnh cây</text>',
    ]

    # Level bands
    band_labels = [
        (0, "Tầng 0 (Gốc — Bước 0)"),
        (1, f"Tầng 1 (Bước 1–{len(lv1)})"),
        (2, f"Tầng 2 (Bước {len(lv1) + 1}–{len(lv1) + len(lv2)})"),
    ]
    for lvl, label in band_labels:
        by = level_y[lvl] - 62
        parts.append(
            f'<rect x="24" y="{by:.1f}" width="{W - 48}" height="130" rx="10" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.2"/>'
        )
        parts.append(
            f'<text x="38" y="{by + 20:.1f}" font-size="12" font-weight="700" fill="#64748b">{html.escape(label)}</text>'
        )

    # Tree edges
    for idx, e in enumerate(cluster["tree_edges"]):
        u, v = e["source"], e["target"]
        calls_n = e["interface_call_count"]
        x1, y1 = node_pos[u]
        x2, y2 = node_pos[v]
        sx, sy = x1, y1 + box_h / 2
        ex, ey = x2, y2 - box_h / 2 - 3
        cy1 = sy + (ey - sy) * 0.45
        cy2 = ey - (ey - sy) * 0.45
        stroke_w = "2.4" if calls_n > 0 else "1.6"
        stroke_col = "#0f172a" if calls_n > 0 else "#64748b"
        parts.append(
            f'<path d="M {sx:.1f} {sy:.1f} C {sx:.1f} {cy1:.1f}, {ex:.1f} {cy2:.1f}, {ex:.1f} {ey:.1f}" '
            f'fill="none" stroke="{stroke_col}" stroke-width="{stroke_w}" marker-end="url(#arrow-tree)"/>'
        )
        if calls_n > 0:
            # Stagger t along cubic Bezier so adjacent edge badges don't collide
            t = [0.50, 0.36, 0.64, 0.43, 0.57][idx % 5]
            u_t = 1.0 - t
            lx = (u_t**3) * sx + 3 * (u_t**2) * t * sx + 3 * u_t * (t**2) * ex + (t**3) * ex
            ly = (u_t**3) * sy + 3 * (u_t**2) * t * cy1 + 3 * u_t * (t**2) * cy2 + (t**3) * ey
            parts.append(
                f'<rect x="{lx - 26:.1f}" y="{ly - 9:.1f}" width="52" height="16" rx="4" fill="#dbeafe" stroke="#2563eb" stroke-width="0.8"/>'
            )
            parts.append(
                f'<text x="{lx:.1f}" y="{ly + 3:.1f}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1d4ed8">{calls_n} calls</text>'
            )

    # Back / same-level edges (dashed red curve)
    for idx, e in enumerate(cluster["back_or_same_level_edges"]):
        u, v = e["source"], e["target"]
        calls_n = e["interface_call_count"]
        x1, y1 = node_pos[u]
        x2, y2 = node_pos[v]
        if abs(y1 - y2) < 5:
            # Same-level arc below the boxes
            arc_dir = 1 if idx % 2 == 0 else -1
            sy = y1 + (box_h / 2 if arc_dir > 0 else -box_h / 2)
            ey = y2 + (box_h / 2 if arc_dir > 0 else -box_h / 2)
            mx = (x1 + x2) / 2
            my = sy + arc_dir * (38 + 12 * (idx % 3))
            parts.append(
                f'<path d="M {x1:.1f} {sy:.1f} Q {mx:.1f} {my:.1f} {x2:.1f} {ey:.1f}" '
                f'fill="none" stroke="#dc2626" stroke-width="1.4" stroke-dasharray="5 4" marker-end="url(#arrow-back)"/>'
            )
            if calls_n > 0:
                parts.append(
                    f'<text x="{mx:.1f}" y="{(sy + my) / 2:.1f}" text-anchor="middle" font-size="10" font-weight="700" fill="#b91c1c">{calls_n}</text>'
                )
        else:
            # Upward back-edge routed to the side
            sx = x1 + box_w / 2
            ex = x2 + box_w / 2
            cx_ctrl = max(sx, ex) + 55 + 15 * (idx % 3)
            parts.append(
                f'<path d="M {sx:.1f} {y1:.1f} C {cx_ctrl:.1f} {y1:.1f}, {cx_ctrl:.1f} {y2:.1f}, {ex:.1f} {y2:.1f}" '
                f'fill="none" stroke="#dc2626" stroke-width="1.4" stroke-dasharray="5 4" marker-end="url(#arrow-back)"/>'
            )

    # Nodes
    for name in ordered_nodes:
        x, y = node_pos[name]
        info = mod_by_name[name]
        pkg = info["package_l2"]
        col = pkg_colors[pkg]
        has_v2 = info["has_unit_v2"] == "True"
        v2_cnt = info["unit_v2_count"]
        step = step_of[name]
        is_root = name == root

        bx = x - box_w / 2
        by = y - box_h / 2
        border_col = "#0f172a" if is_root else col
        border_w = "2.8" if is_root else "1.8"
        fill_col = "#eff6ff" if is_root else "#ffffff"

        parts.append(
            f'<rect x="{bx:.1f}" y="{by:.1f}" width="{box_w}" height="{box_h}" rx="8" '
            f'fill="{fill_col}" stroke="{border_col}" stroke-width="{border_w}"/>'
        )
        # Step badge
        badge_col = "#0f172a" if is_root else col
        parts.append(
            f'<rect x="{bx + 8:.1f}" y="{by + 8:.1f}" width="60" height="18" rx="4" fill="{badge_col}"/>'
        )
        parts.append(
            f'<text x="{bx + 38:.1f}" y="{by + 20.5:.1f}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#ffffff">Bước {step}</text>'
        )
        # Unit v2 badge
        if has_v2:
            parts.append(
                f'<rect x="{bx + box_w - 72:.1f}" y="{by + 8:.1f}" width="64" height="18" rx="4" fill="#dcfce7" stroke="#16a34a" stroke-width="0.8"/>'
            )
            parts.append(
                f'<text x="{bx + box_w - 40:.1f}" y="{by + 20.5:.1f}" text-anchor="middle" font-size="10" font-weight="700" fill="#15803d">v2: {v2_cnt}</text>'
            )
        else:
            parts.append(
                f'<rect x="{bx + box_w - 72:.1f}" y="{by + 8:.1f}" width="64" height="18" rx="4" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="0.8"/>'
            )
            parts.append(
                f'<text x="{bx + box_w - 40:.1f}" y="{by + 20.5:.1f}" text-anchor="middle" font-size="10" fill="#64748b">chưa có v2</text>'
            )

        # Module name (split cleanly if long)
        if len(name) <= 28:
            parts.append(
                f'<text x="{x:.1f}" y="{by + 45:.1f}" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f172a">{html.escape(name)}</text>'
            )
        else:
            split_idx = name.rfind(".", 0, 26)
            if split_idx == -1:
                split_idx = 24
            line1, line2 = name[: split_idx + 1], name[split_idx + 1 :]
            parts.append(
                f'<text x="{x:.1f}" y="{by + 40:.1f}" text-anchor="middle" font-size="10.8" font-weight="700" fill="#0f172a">{html.escape(line1)}</text>'
            )
            parts.append(
                f'<text x="{x:.1f}" y="{by + 54:.1f}" text-anchor="middle" font-size="10.8" font-weight="700" fill="#0f172a">{html.escape(line2)}</text>'
            )

    # Legend at bottom
    ly = H - 54
    parts.extend([
        f'<line x1="36" y1="{ly}" x2="72" y2="{ly}" stroke="#0f172a" stroke-width="2.4" marker-end="url(#arrow-tree)"/>',
        f'<text x="80" y="{ly + 4}" font-size="12" fill="#334155">Cạnh cây (tạo thứ tự tích hợp từ trên xuống; nhãn xanh = số lời gọi qua chỗ nối)</text>',
        f'<line x1="600" y1="{ly}" x2="636" y2="{ly}" stroke="#dc2626" stroke-width="1.5" stroke-dasharray="5 4" marker-end="url(#arrow-back)"/>',
        f'<text x="644" y="{ly + 4}" font-size="12" fill="#334155">Cạnh ngược / cùng tầng (ghi nhận riêng, không tạo bước lắp)</text>',
    ])

    parts.append("</svg>")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text("\n".join(parts), encoding="utf-8")


def write_interactive_html(
    data: dict,
    pkg_colors: dict[str, str],
    pos: dict[str, tuple[float, float]],
    pkg_centers: dict[str, tuple[float, float, float]],
    dest: Path,
) -> None:
    """Write standalone offline 02_module.html (zero CDN) with pan/zoom, package filter, cluster highlight, and inspection."""
    modules = data["modules"]
    edges = data["edges"]
    summary = data["summary"]
    clusters = summary["cluster_selection"]["selected_clusters"]

    nodes_payload = [
        {
            "id": m["module"],
            "pkg": m["package_l2"],
            "in_deg": int(m["in_degree"]),
            "out_deg": int(m["out_degree"]),
            "is_base": m["is_base_module"] == "True",
            "has_v2": m["has_unit_v2"] == "True",
            "v2_count": int(m["unit_v2_count"]),
            "v2_ids": [x for x in m["unit_v2_ids"].split(";") if x],
            "x": round(pos[m["module"]][0], 1),
            "y": round(pos[m["module"]][1], 1),
        }
        for m in modules
    ]
    edges_payload = [
        {
            "s": e["source_module"],
            "t": e["target_module"],
            "sp": e["source_pkg"],
            "tp": e["target_pkg"],
            "calls": int(e["call_count"]),
            "base": e["target_is_base"] == "True",
        }
        for e in edges
    ]
    halos_payload = [
        {
            "pkg": pkg,
            "x": round(vals[0], 1),
            "y": round(vals[1], 1),
            "r": round(vals[2], 1),
            "color": pkg_colors[pkg],
        }
        for pkg, vals in sorted(pkg_centers.items())
    ]

    graph_payload = {
        "nodes": nodes_payload,
        "edges": edges_payload,
        "halos": halos_payload,
        "pkgColors": pkg_colors,
        "clusters": clusters,
        "metrics": summary["metrics"],
    }
    payload_json = json.dumps(graph_payload, ensure_ascii=False)

    html_doc = f"""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Đồ thị phụ thuộc toàn project pretalx (466 module)</title>
  <style>
    * {{ box-sizing: border-box; }}
    html, body {{ margin: 0; padding: 0; height: 100%; font-family: "Segoe UI", Arial, sans-serif; background: #f8fafc; color: #0f172a; overflow: hidden; }}
    .app {{ display: grid; grid-template-columns: 330px 1fr; height: 100vh; }}
    .sidebar {{ background: #ffffff; border-right: 1px solid #cbd5e1; padding: 14px 16px; display: flex; flex-direction: column; gap: 12px; overflow-y: auto; }}
    .title {{ font-size: 16px; font-weight: 700; line-height: 1.3; }}
    .subtitle {{ font-size: 12px; color: #475569; }}
    .section {{ border-top: 1px solid #e2e8f0; padding-top: 10px; }}
    .section-title {{ font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.04em; color: #475569; margin-bottom: 6px; }}
    .btn-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 6px; }}
    button, select, input {{ font-family: inherit; font-size: 12.5px; }}
    button {{ cursor: pointer; border: 1px solid #cbd5e1; background: #f8fafc; color: #0f172a; border-radius: 6px; padding: 6px 8px; font-weight: 600; text-align: left; }}
    button:hover {{ background: #e2e8f0; }}
    button.active {{ background: #1d4ed8; color: #ffffff; border-color: #1d4ed8; }}
    select, input[type="text"] {{ width: 100%; padding: 6px 8px; border: 1px solid #cbd5e1; border-radius: 6px; background: #ffffff; }}
    .zoom-bar {{ display: flex; gap: 6px; }}
    .zoom-bar button {{ text-align: center; flex: 1; }}
    .info-box {{ background: #f1f5f9; border: 1px solid #cbd5e1; border-radius: 8px; padding: 10px; font-size: 12px; line-height: 1.45; max-height: 360px; overflow-y: auto; }}
    .info-box ul {{ margin: 4px 0 8px 16px; padding: 0; }}
    .info-box li {{ margin: 2px 0; cursor: pointer; color: #1d4ed8; }}
    .info-box li:hover {{ text-decoration: underline; }}
    .badge {{ display: inline-block; padding: 1px 6px; border-radius: 4px; font-size: 11px; font-weight: 700; margin-right: 4px; }}
    .badge-base {{ background: #fef3c7; color: #92400e; border: 1px solid #f59e0b; }}
    .badge-v2 {{ background: #dcfce7; color: #166534; border: 1px solid #16a34a; }}
    .badge-c {{ background: #dbeafe; color: #1e40af; border: 1px solid #3b82f6; }}
    .canvas-wrap {{ position: relative; background: #f8fafc; overflow: hidden; }}
    svg {{ width: 100%; height: 100%; display: block; cursor: grab; user-select: none; }}
    svg.dragging {{ cursor: grabbing; }}
    .overlay-banner {{ position: absolute; top: 12px; left: 16px; background: rgba(255,255,255,0.95); border: 1px solid #cbd5e1; border-radius: 8px; padding: 8px 12px; font-size: 12.5px; box-shadow: 0 2px 8px rgba(15,23,42,0.08); pointer-events: none; max-width: 680px; }}
    .legend-bar {{ position: absolute; bottom: 12px; left: 16px; background: rgba(255,255,255,0.94); border: 1px solid #cbd5e1; border-radius: 8px; padding: 6px 12px; font-size: 11.5px; display: flex; gap: 14px; align-items: center; pointer-events: none; }}
    .dot {{ display: inline-block; width: 10px; height: 10px; border-radius: 50%; margin-right: 4px; vertical-align: middle; }}
  </style>
</head>
<body>
  <div class="app">
    <aside class="sidebar">
      <div>
        <div class="title">Đồ thị phụ thuộc toàn project pretalx</div>
        <div class="subtitle" id="statsLine"></div>
      </div>

      <div class="section">
        <div class="section-title">Tô sáng cụm tích hợp</div>
        <div class="btn-grid" id="clusterBtns">
          <button data-cluster="">Toàn bộ đồ thị</button>
          <button data-cluster="C1">C1 · common.models.log</button>
          <button data-cluster="C2">C2 · cfp.views.wizard</button>
          <button data-cluster="C3">C3 · access_code form</button>
          <button data-cluster="C4">C4 · schedule.models.room</button>
        </div>
      </div>

      <div class="section">
        <div class="section-title">Lọc theo Package cấp 2</div>
        <select id="pkgFilter">
          <option value="">-- Tất cả 17 packages --</option>
        </select>
      </div>

      <div class="section">
        <div class="section-title">Tìm module</div>
        <input type="text" id="searchInput" placeholder="Ví dụ: event.domain.team" />
      </div>

      <div class="section">
        <div class="section-title">Phóng to / Thu nhỏ &amp; Kéo</div>
        <div class="zoom-bar">
          <button id="zoomIn">+ Phóng</button>
          <button id="zoomOut">- Thu</button>
          <button id="zoomReset">Khớp màn hình</button>
        </div>
      </div>

      <div class="section">
        <div class="section-title">Chi tiết lựa chọn</div>
        <div class="info-box" id="infoBox">
          Bấm vào một module bất kỳ trên đồ thị để xem các module nó phụ thuộc (import ra) và các module phụ thuộc vào nó (import vào), hoặc chọn 1 trong 4 cụm ở trên.
        </div>
      </div>
    </aside>

    <main class="canvas-wrap">
      <svg id="graphSvg" viewBox="0 0 2200 1640" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <marker id="arrow-hi" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">
            <path d="M 0 1 L 9 5 L 0 9 z" fill="#1d4ed8"/>
          </marker>
          <marker id="arrow-back" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">
            <path d="M 0 1 L 9 5 L 0 9 z" fill="#dc2626"/>
          </marker>
        </defs>
        <g id="viewport">
          <g id="layerHalos"></g>
          <g id="layerEdges"></g>
          <g id="layerNodes"></g>
          <g id="layerLabels"></g>
        </g>
      </svg>
      <div class="overlay-banner" id="bannerText">Chế độ: Toàn đồ thị (466 module · 1.753 cạnh import)</div>
      <div class="legend-bar">
        <span><span class="dot" style="background:#2563eb;border:2px solid #f59e0b"></span>Module nền (12)</span>
        <span><span class="dot" style="background:#2563eb;border:1px solid #0f172a"></span>Module thường / có unit v2 (chấm trắng)</span>
        <span><span class="dot" style="background:#fee2e2;border:2.5px solid #dc2626"></span>Gốc cụm (Tầng 0)</span>
        <span><span class="dot" style="background:#dbeafe;border:2px solid #1d4ed8"></span>Tầng 1</span>
        <span><span class="dot" style="background:#d1fae5;border:2px solid #059669"></span>Tầng 2</span>
      </div>
    </main>
  </div>

  <script>
    const DATA = {payload_json};
    const SVG_NS = "http://www.w3.org/2000/svg";
    const nodeMap = new Map(DATA.nodes.map(n => [n.id, n]));
    const clusterMap = new Map(DATA.clusters.map(c => [c.cluster_id, c]));
    const outAdj = new Map();
    const inAdj = new Map();
    for (const n of DATA.nodes) {{ outAdj.set(n.id, []); inAdj.set(n.id, []); }}
    for (const e of DATA.edges) {{
      outAdj.get(e.s).push(e);
      inAdj.get(e.t).push(e);
    }}

    const statsLine = document.getElementById("statsLine");
    statsLine.textContent = `${{DATA.metrics.module_count}} module · ${{DATA.metrics.import_edge_count}} cạnh · ${{DATA.metrics.package_l2_count}} package · ${{DATA.metrics.base_module_count}} module nền`;

    const pkgSelect = document.getElementById("pkgFilter");
    const pkgs = [...new Set(DATA.nodes.map(n => n.pkg))].sort();
    for (const p of pkgs) {{
      const cnt = DATA.nodes.filter(n => n.pkg === p).length;
      const opt = document.createElement("option");
      opt.value = p;
      opt.textContent = `${{p}} (${{cnt}} module)`;
      pkgSelect.appendChild(opt);
    }}

    const svg = document.getElementById("graphSvg");
    const layerHalos = document.getElementById("layerHalos");
    const layerEdges = document.getElementById("layerEdges");
    const layerNodes = document.getElementById("layerNodes");
    const layerLabels = document.getElementById("layerLabels");
    const bannerText = document.getElementById("bannerText");
    const infoBox = document.getElementById("infoBox");

    function el(tag, attrs = {{}}) {{
      const node = document.createElementNS(SVG_NS, tag);
      for (const [k, v] of Object.entries(attrs)) node.setAttribute(k, v);
      return node;
    }}

    // Build SVG elements once
    const haloEls = new Map();
    for (const h of DATA.halos) {{
      const g = el("g");
      const c = el("circle", {{ cx: h.x, cy: h.y, r: h.r, fill: h.color, "fill-opacity": 0.06, stroke: h.color, "stroke-opacity": 0.25, "stroke-width": 1.5, "stroke-dasharray": "5 4" }});
      const t = el("text", {{ x: h.x, y: h.y - h.r - 8, "text-anchor": "middle", "font-size": 14, "font-weight": 700, fill: h.color }});
      t.textContent = h.pkg;
      g.appendChild(c); g.appendChild(t);
      layerHalos.appendChild(g);
      haloEls.set(h.pkg, g);
    }}

    const edgeEls = [];
    for (const e of DATA.edges) {{
      const s = nodeMap.get(e.s), t = nodeMap.get(e.t);
      const line = el("line", {{
        x1: s.x, y1: s.y, x2: t.x, y2: t.y,
        stroke: DATA.pkgColors[e.sp], "stroke-width": 0.85, "stroke-opacity": e.base ? 0.10 : 0.18
      }});
      layerEdges.appendChild(line);
      edgeEls.push({{ data: e, el: line }});
    }}

    const nodeEls = new Map();
    for (const n of DATA.nodes) {{
      const g = el("g", {{ style: "cursor:pointer" }});
      const r = n.is_base ? 10.5 : (n.has_v2 ? 6.5 : 5.2);
      const circle = el("circle", {{
        cx: n.x, cy: n.y, r,
        fill: DATA.pkgColors[n.pkg],
        stroke: n.is_base ? "#f59e0b" : "#0f172a",
        "stroke-width": n.is_base ? 3 : 1
      }});
      g.appendChild(circle);
      if (n.has_v2) {{
        g.appendChild(el("circle", {{ cx: n.x, cy: n.y, r: 2.2, fill: "#ffffff", "pointer-events": "none" }}));
      }}
      const title = el("title");
      title.textContent = `${{n.id}} (pkg=${{n.pkg}}, in=${{n.in_deg}}, out=${{n.out_deg}}, v2=${{n.v2_count}})`;
      g.appendChild(title);
      g.addEventListener("click", (ev) => {{ ev.stopPropagation(); selectNode(n.id); }});
      layerNodes.appendChild(g);
      nodeEls.set(n.id, {{ data: n, g, circle, baseR: r }});
    }}

    let state = {{ clusterId: "", pkg: "", selectedNode: "", search: "" }};
    let viewBox = {{ x: 0, y: 0, w: 2200, h: 1640 }};

    function applyViewBox() {{
      svg.setAttribute("viewBox", `${{viewBox.x.toFixed(1)}} ${{viewBox.y.toFixed(1)}} ${{viewBox.w.toFixed(1)}} ${{viewBox.h.toFixed(1)}}`);
    }}

    function resetView() {{
      viewBox = {{ x: 0, y: 0, w: 2200, h: 1640 }};
      applyViewBox();
    }}

    let placedLabels = [];

    function addLabel(nx, ny, text, color, bg = "#ffffff", border = "#cbd5e1", bold = true) {{
      const g = el("g", {{ "pointer-events": "none" }});
      const w = Math.max(70, text.length * 6.8 + 14);
      const h = 18;
      let cx = nx;
      let top = ny - 26;

      // Avoid overlapping previously placed labels
      for (let attempt = 0; attempt < 18; attempt++) {{
        const dir = attempt % 2 === 0 ? -1 : 1;
        const step = Math.ceil(attempt / 2) * 21;
        const tryTop = (ny - 26) + dir * step;
        const tryCx = nx + (attempt >= 8 ? (attempt % 4 === 0 ? 75 : -75) : 0);
        const box = {{ l: tryCx - w / 2 - 2, r: tryCx + w / 2 + 2, t: tryTop - 2, b: tryTop + h + 2 }};
        const hit = placedLabels.some(p => !(box.r < p.l || box.l > p.r || box.b < p.t || box.t > p.b));
        if (!hit && tryTop > 10 && tryTop < 1600) {{
          cx = tryCx;
          top = tryTop;
          placedLabels.push(box);
          break;
        }}
        if (attempt === 17) {{
          placedLabels.push({{ l: cx - w / 2, r: cx + w / 2, t: top, b: top + h }});
        }}
      }}

      if (Math.hypot(cx - nx, (top + h / 2) - ny) > 28) {{
        g.appendChild(el("line", {{ x1: nx, y1: ny, x2: cx, y2: top + h / 2, stroke: border, "stroke-width": 0.9, "stroke-dasharray": "2 2" }}));
      }}
      const rect = el("rect", {{ x: cx - w / 2, y: top, width: w, height: h, rx: 4, fill: bg, stroke: border, "stroke-width": 1, opacity: 0.95 }});
      const t = el("text", {{ x: cx, y: top + 12.5, "text-anchor": "middle", "font-size": 11, "font-weight": bold ? 700 : 500, fill: color }});
      t.textContent = text;
      g.appendChild(rect); g.appendChild(t);
      layerLabels.appendChild(g);
    }}

    function render() {{
      layerLabels.innerHTML = "";
      placedLabels = [];
      const c = state.clusterId ? clusterMap.get(state.clusterId) : null;
      const clusterMods = c ? new Set([...c.levels.level0, ...c.levels.level1, ...c.levels.level2]) : null;
      const clusterTreeEdges = c ? new Set(c.tree_edges.map(e => `${{e.source}}->${{e.target}}`)) : null;
      const clusterBackEdges = c ? new Set(c.back_or_same_level_edges.map(e => `${{e.source}}->${{e.target}}`)) : null;

      const sel = state.selectedNode;
      const selOut = sel ? new Set(outAdj.get(sel).map(e => e.t)) : null;
      const selIn = sel ? new Set(inAdj.get(sel).map(e => e.s)) : null;
      const q = state.search.trim().toLowerCase();

      for (const [pkg, g] of haloEls.entries()) {{
        const vis = !state.pkg || state.pkg === pkg;
        g.setAttribute("opacity", c ? (vis ? 0.32 : 0.05) : (vis ? 1 : 0.08));
      }}

      for (const item of edgeEls) {{
        const e = item.data;
        const key = `${{e.s}}->${{e.t}}`;
        const line = item.el;
        line.removeAttribute("marker-end");
        line.removeAttribute("stroke-dasharray");

        if (c) {{
          if (clusterTreeEdges.has(key)) {{
            line.setAttribute("stroke", "#1d4ed8");
            line.setAttribute("stroke-width", 2.6);
            line.setAttribute("stroke-opacity", 0.92);
            line.setAttribute("marker-end", "url(#arrow-hi)");
          }} else if (clusterBackEdges.has(key)) {{
            line.setAttribute("stroke", "#dc2626");
            line.setAttribute("stroke-width", 2.0);
            line.setAttribute("stroke-opacity", 0.85);
            line.setAttribute("stroke-dasharray", "6 4");
            line.setAttribute("marker-end", "url(#arrow-back)");
          }} else {{
            line.setAttribute("stroke", DATA.pkgColors[e.sp]);
            line.setAttribute("stroke-width", 0.65);
            line.setAttribute("stroke-opacity", 0.04);
          }}
        }} else if (sel) {{
          if (e.s === sel) {{
            line.setAttribute("stroke", "#1d4ed8");
            line.setAttribute("stroke-width", 2.2);
            line.setAttribute("stroke-opacity", 0.85);
            line.setAttribute("marker-end", "url(#arrow-hi)");
          }} else if (e.t === sel) {{
            line.setAttribute("stroke", "#059669");
            line.setAttribute("stroke-width", 2.0);
            line.setAttribute("stroke-opacity", 0.82);
            line.setAttribute("marker-end", "url(#arrow-hi)");
          }} else {{
            line.setAttribute("stroke", DATA.pkgColors[e.sp]);
            line.setAttribute("stroke-width", 0.65);
            line.setAttribute("stroke-opacity", 0.05);
          }}
        }} else if (state.pkg) {{
          const inPkg = e.sp === state.pkg || e.tp === state.pkg;
          line.setAttribute("stroke", DATA.pkgColors[e.sp]);
          line.setAttribute("stroke-width", inPkg ? 1.1 : 0.65);
          line.setAttribute("stroke-opacity", inPkg ? 0.38 : 0.03);
        }} else {{
          line.setAttribute("stroke", DATA.pkgColors[e.sp]);
          line.setAttribute("stroke-width", 0.85);
          line.setAttribute("stroke-opacity", e.base ? 0.10 : 0.18);
        }}
      }}

      for (const [id, item] of nodeEls.entries()) {{
        const n = item.data;
        let op = 1.0;
        let r = item.baseR;
        let stroke = n.is_base ? "#f59e0b" : "#0f172a";
        let sw = n.is_base ? 3 : 1;

        if (c) {{
          if (id === c.root_module) {{
            op = 1.0; r = 13; stroke = "#dc2626"; sw = 3.5;
            addLabel(n.x, n.y, `[Gốc T0] ${{id}}`, "#991b1b", "#fee2e2", "#dc2626");
          }} else if (c.levels.level1.includes(id)) {{
            op = 1.0; r = 10; stroke = "#1d4ed8"; sw = 2.6;
            addLabel(n.x, n.y, `[T1] ${{id}}`, "#1e3a8a", "#dbeafe", "#2563eb");
          }} else if (c.levels.level2.includes(id)) {{
            op = 1.0; r = 9; stroke = "#047857"; sw = 2.2;
            addLabel(n.x, n.y, `[T2] ${{id}}`, "#065f46", "#d1fae5", "#059669");
          }} else {{
            op = 0.08;
          }}
        }} else if (sel) {{
          if (id === sel) {{
            op = 1.0; r = 12; stroke = "#1d4ed8"; sw = 3;
            addLabel(n.x, n.y - 6, id, "#1e3a8a", "#dbeafe", "#1d4ed8");
          }} else if (selOut.has(id) || selIn.has(id)) {{
            op = 1.0; r = 8.5; stroke = selOut.has(id) ? "#1d4ed8" : "#059669"; sw = 2.2;
            addLabel(n.x, n.y - 4, id, "#0f172a", "#ffffff", "#94a3b8", false);
          }} else {{
            op = 0.08;
          }}
        }} else {{
          if (state.pkg && n.pkg !== state.pkg) op = 0.08;
          if (q && !id.toLowerCase().includes(q)) op = Math.min(op, 0.12);
          if (q && id.toLowerCase().includes(q)) {{
            r = 10; stroke = "#dc2626"; sw = 2.5;
            addLabel(n.x, n.y - 5, id, "#991b1b", "#fef2f2", "#dc2626");
          }} else if (n.is_base && (!state.pkg || n.pkg === state.pkg)) {{
            addLabel(n.x, n.y - 6, id, "#92400e", "#fffbeb", "#f59e0b", true);
          }}
        }}

        item.g.setAttribute("opacity", op);
        item.circle.setAttribute("r", r);
        item.circle.setAttribute("stroke", stroke);
        item.circle.setAttribute("stroke-width", sw);
      }}

      if (c) {{
        bannerText.innerHTML = `<strong>Tô sáng Cụm ${{c.cluster_id}}: ${{c.root_module}}</strong> (package <code>${{c.root_pkg}}</code> · ${{c.module_count}} module · ${{c.unit_v2_module_count}} có unit v2 · ${{c.tree_edges.length}} cạnh cây xanh · ${{c.back_or_same_level_edges.length}} cạnh ngược đỏ)`;
      }} else if (sel) {{
        const n = nodeMap.get(sel);
        bannerText.innerHTML = `<strong>Module: ${{sel}}</strong> · import ra: ${{n.out_deg}} · được import vào: ${{n.in_deg}}`;
      }} else if (state.pkg) {{
        bannerText.innerHTML = `Lọc theo package: <strong>${{state.pkg}}</strong>`;
      }} else {{
        bannerText.textContent = "Chế độ: Toàn đồ thị (466 module · 1.753 cạnh import · 12 module nền)";
      }}
    }}

    function showClusterInfo(cid) {{
      const c = clusterMap.get(cid);
      if (!c) return;
      const mkList = (arr) => arr.map(m => `<li onclick="selectNode('${{m}}')">${{m}}</li>`).join("");
      infoBox.innerHTML = `
        <div><span class="badge badge-c">${{c.cluster_id}}</span><strong>${{c.root_module}}</strong></div>
        <div>Package: <b>${{c.root_pkg}}</b> · ${{c.module_count}} module (${{c.unit_v2_module_count}} có unit v2)</div>
        <div style="margin-top:6px"><b>Tầng 0 (Gốc):</b><ul>${{mkList(c.levels.level0)}}</ul></div>
        <div><b>Tầng 1 (${{c.levels.level1.length}}):</b><ul>${{mkList(c.levels.level1)}}</ul></div>
        <div><b>Tầng 2 (${{c.levels.level2.length}}):</b><ul>${{mkList(c.levels.level2)}}</ul></div>
      `;
    }}

    window.selectNode = function(id) {{
      state.selectedNode = id;
      state.clusterId = "";
      document.querySelectorAll("#clusterBtns button").forEach(b => b.classList.toggle("active", b.dataset.cluster === ""));
      const n = nodeMap.get(id);
      const outs = outAdj.get(id).map(e => e.t).sort();
      const ins = inAdj.get(id).map(e => e.s).sort();
      const mkList = (arr) => arr.length ? arr.map(m => `<li onclick="selectNode('${{m}}')">${{m}}</li>`).join("") : "<i>Không có</i>";
      infoBox.innerHTML = `
        <div><strong>${{n.id}}</strong></div>
        <div style="margin:4px 0">
          Package: <b>${{n.pkg}}</b>
          ${{n.is_base ? '<span class="badge badge-base">Module nền</span>' : ''}}
          ${{n.has_v2 ? `<span class="badge badge-v2">${{n.v2_count}} unit v2</span>` : ''}}
        </div>
        <div><b>Nó phụ thuộc vào (${{outs.length}}):</b><ul>${{mkList(outs)}}</ul></div>
        <div><b>Các module phụ thuộc vào nó (${{ins.length}}):</b><ul>${{mkList(ins)}}</ul></div>
      `;
      render();
    }};

    function selectCluster(cid) {{
      state.clusterId = cid;
      state.selectedNode = "";
      document.querySelectorAll("#clusterBtns button").forEach(b => b.classList.toggle("active", b.dataset.cluster === cid));
      if (cid) showClusterInfo(cid);
      else infoBox.textContent = "Bấm vào một module bất kỳ trên đồ thị để xem phụ thuộc vào/ra, hoặc chọn 1 trong 4 cụm ở trên.";
      resetView();
      render();
    }}

    document.querySelectorAll("#clusterBtns button").forEach(btn => {{
      btn.addEventListener("click", () => selectCluster(btn.dataset.cluster));
    }});
    pkgSelect.addEventListener("change", () => {{
      state.pkg = pkgSelect.value;
      state.clusterId = "";
      state.selectedNode = "";
      document.querySelectorAll("#clusterBtns button").forEach(b => b.classList.toggle("active", b.dataset.cluster === ""));
      render();
    }});
    document.getElementById("searchInput").addEventListener("input", (e) => {{
      state.search = e.target.value;
      render();
    }});

    // Zoom & pan
    function zoomBy(factor, cx = viewBox.x + viewBox.w / 2, cy = viewBox.y + viewBox.h / 2) {{
      const nw = Math.max(220, Math.min(4400, viewBox.w * factor));
      const nh = Math.max(164, Math.min(3280, viewBox.h * factor));
      viewBox.x = cx - (cx - viewBox.x) * (nw / viewBox.w);
      viewBox.y = cy - (cy - viewBox.y) * (nh / viewBox.h);
      viewBox.w = nw; viewBox.h = nh;
      applyViewBox();
    }}
    document.getElementById("zoomIn").addEventListener("click", () => zoomBy(0.75));
    document.getElementById("zoomOut").addEventListener("click", () => zoomBy(1.33));
    document.getElementById("zoomReset").addEventListener("click", resetView);
    svg.addEventListener("wheel", (e) => {{
      e.preventDefault();
      const rect = svg.getBoundingClientRect();
      const px = viewBox.x + ((e.clientX - rect.left) / rect.width) * viewBox.w;
      const py = viewBox.y + ((e.clientY - rect.top) / rect.height) * viewBox.h;
      zoomBy(e.deltaY < 0 ? 0.85 : 1.18, px, py);
    }}, {{ passive: false }});

    let dragging = false, dragStart = null, vbStart = null;
    svg.addEventListener("mousedown", (e) => {{
      dragging = true;
      svg.classList.add("dragging");
      dragStart = {{ x: e.clientX, y: e.clientY }};
      vbStart = {{ ...viewBox }};
    }});
    window.addEventListener("mousemove", (e) => {{
      if (!dragging) return;
      const rect = svg.getBoundingClientRect();
      const dx = ((e.clientX - dragStart.x) / rect.width) * vbStart.w;
      const dy = ((e.clientY - dragStart.y) / rect.height) * vbStart.h;
      viewBox.x = vbStart.x - dx;
      viewBox.y = vbStart.y - dy;
      applyViewBox();
    }});
    window.addEventListener("mouseup", () => {{ dragging = false; svg.classList.remove("dragging"); }});
    svg.addEventListener("click", () => {{
      if (state.selectedNode) {{ state.selectedNode = ""; render(); }}
    }});

    // Initial state from ?cluster=Cx URL query parameter
    const params = new URLSearchParams(window.location.search);
    const initCluster = params.get("cluster") || "";
    selectCluster(clusterMap.has(initCluster) ? initCluster : "");
  </script>
</body>
</html>
"""
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html_doc, encoding="utf-8")


def find_browser_exe() -> str | None:
    """Locate Chrome or Edge executable on the system for headless HTML screenshots."""
    candidates = [
        shutil.which("chrome"),
        shutil.which("msedge"),
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    ]
    for c in candidates:
        if c and Path(c).exists():
            return c
    return None


def capture_cluster_screenshots(
    html_path: Path, cluster_ids: list[str], out_graph_dir: Path
) -> list[Path]:
    """Capture cum_Cx_trong_toan_do_thi.png from 02_module.html for each cluster."""
    browser = find_browser_exe()
    if not browser:
        raise RuntimeError(
            "Không tìm thấy Chrome hoặc Edge để chụp ảnh từ 02_module.html."
        )

    abs_html = html_path.resolve().as_uri()
    saved: list[Path] = []
    for cid in cluster_ids:
        png_path = (out_graph_dir / f"cum_{cid}_trong_toan_do_thi.png").resolve()
        url = f"{abs_html}?cluster={cid}"
        cmd = [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            "--window-size=1600,1000",
            "--virtual-time-budget=2000",
            f"--screenshot={png_path}",
            url,
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        saved.append(png_path)
    return saved


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, default=Path("integration_v2"))
    parser.add_argument(
        "--skip-screenshots",
        action="store_true",
        help="Only generate SVGs and 02_module.html without capturing PNG screenshots",
    )
    args = parser.parse_args()

    data = load_graph_data(args.out_dir)
    graph_dir = args.out_dir / "do_thi"
    mod_by_name = {m["module"]: m for m in data["modules"]}
    pkg_colors = assign_package_colors(data["summary"]["packages_l2"])

    pkg_svg = graph_dir / "01_package.svg"
    draw_package_svg(data, pkg_colors, pkg_svg)

    pos, pkg_centers = compute_module_positions(data["modules"])
    mod_svg = graph_dir / "02_module.svg"
    draw_module_svg(data, pkg_colors, pos, pkg_centers, mod_svg)

    mod_html = graph_dir / "02_module.html"
    write_interactive_html(data, pkg_colors, pos, pkg_centers, mod_html)

    clusters = data["summary"]["cluster_selection"]["selected_clusters"]
    cluster_svgs: list[Path] = []
    for c in clusters:
        c_svg = graph_dir / f"cum_{c['cluster_id']}.svg"
        draw_cluster_svg(c, mod_by_name, pkg_colors, c_svg)
        cluster_svgs.append(c_svg)

    pngs: list[Path] = []
    if not args.skip_screenshots:
        pngs = capture_cluster_screenshots(
            mod_html, [c["cluster_id"] for c in clusters], graph_dir
        )

    print(
        f"Generated {pkg_svg.name}, {mod_svg.name}, {mod_html.name}, "
        f"{len(cluster_svgs)} cluster SVGs, {len(pngs)} cluster PNG screenshots."
    )


if __name__ == "__main__":
    main()
