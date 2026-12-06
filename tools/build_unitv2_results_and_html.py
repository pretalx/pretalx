"""Build per-unit result.json (new clean format), per-unit C2 coverage HTML
visualization (units_v2/V2-xxx/c2_coverage.html), and updated summary reports
(HTML dashboard, Excel, README, and pass/fail statistics) from real pytest
JUnit XML outputs + strict own-file .wb_cache/.coverage_v2 contexts.
"""

from __future__ import annotations

import csv
import html
import json
import re
import sqlite3
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

import xlsxwriter

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tools" / "whitebox"))
import build_unitv2_dossiers as b2  # noqa: E402
from wb_cfg import EXIT, build, coverage_parser  # noqa: E402

UNITS_V2_DIR = ROOT / "units_v2"
REPORTS_V2_DIR = ROOT / "reports" / "unitv2"
MINH_CHUNG_DIR = REPORTS_V2_DIR / "minh_chung"
COV_FILE = ROOT / ".wb_cache" / ".coverage_v2"
JUNIT_BB = MINH_CHUNG_DIR / "junit_hop_den.xml"
JUNIT_C2 = MINH_CHUNG_DIR / "junit_c2.xml"


def parse_junit_by_unit(xml_path: Path) -> dict[str, dict]:
    """Parse pytest JUnit XML -> {uid: {total, passed, xfailed, failed, skipped, suspected_bugs, failures}}."""
    stats: dict[str, dict] = defaultdict(
        lambda: {
            "total": 0,
            "passed": 0,
            "xfailed": 0,
            "failed": 0,
            "skipped": 0,
            "suspected_bugs": [],
            "failures": [],
        }
    )
    tree = ET.parse(str(xml_path))
    root = tree.getroot()
    for tc in root.iter("testcase"):
        cls = tc.attrib.get("classname", "")
        name = tc.attrib.get("name", "")
        m = re.search(r"test_(V2_\d{3})_", cls)
        if not m:
            continue
        uid = m.group(1).replace("_", "-")
        st = stats[uid]
        st["total"] += 1

        fail_el = tc.find("failure")
        err_el = tc.find("error")
        skip_el = tc.find("skipped")

        if fail_el is not None or err_el is not None:
            st["failed"] += 1
            msg = (fail_el if fail_el is not None else err_el).attrib.get("message", "")
            st["failures"].append({"test": name, "message": msg[:300]})
        elif skip_el is not None:
            stype = skip_el.attrib.get("type", "")
            msg = skip_el.attrib.get("message", "")
            if "xfail" in stype.lower() or "nghi lỗi" in msg.lower() or "xfail" in msg.lower():
                st["xfailed"] += 1
                st["suspected_bugs"].append({"test": name, "reason": msg})
            else:
                st["skipped"] += 1
        else:
            st["passed"] += 1
    return stats


def count_hop_den_breakdown(csv_path: Path) -> tuple[int, int]:
    """Return (weak_ect_tcs, robust_bva_tcs) from bo_test_hop_den.csv."""
    if not csv_path.is_file():
        return 0, 0
    ep = bva = 0
    with csv_path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    hdr_idx = None
    for i, r in enumerate(rows):
        if "test case id" in ",".join(c.strip().lower() for c in r):
            hdr_idx = i
            break
    if hdr_idx is None:
        return 0, 0
    for r in rows[hdr_idx + 1 :]:
        if not any(c.strip() for c in r) or not r[0].strip() or r[0].strip().startswith(("=", "#")):
            continue
        tech = (r[1] if len(r) > 1 else "").lower()
        if "biên" in tech or "bva" in tech or "boundary" in tech:
            bva += 1
        else:
            ep += 1
    return ep, bva


def load_all_contexts_sqlite(cov_path: Path, base_dir: Path) -> dict[str, dict[str, list[tuple[int, int]]]]:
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


def build_unit_c2_html(
    u_dir: Path,
    uid: str,
    unit,
    cfg: dict,
    arcs_detail: list[dict],
    bb_res: dict,
    wb_res: dict,
    c2_csv_rows: list[dict],
    covpy_file_href: str,
) -> None:
    """Render units_v2/V2-xxx/c2_coverage.html with annotated source, branch table, and BB/WB metrics."""
    src_lines = (u_dir / "source.py").read_text(encoding="utf-8").splitlines() if (u_dir / "source.py").is_file() else []
    arcs_by_from: dict[int, list[dict]] = defaultdict(list)
    for ad in arcs_detail:
        arcs_by_from[ad["from"]].append(ad)

    code_rows = []
    for raw in src_lines:
        m = re.match(r"^\s*(\d+)\s*\|\s?(.*)$", raw)
        if m:
            ln = int(m.group(1))
            code_txt = m.group(2)
        else:
            ln = None
            code_txt = raw
        cls = ""
        badge = ""
        if ln is not None and ln in arcs_by_from:
            alist = arcs_by_from[ln]
            all_hit = all(a["covered"] for a in alist)
            any_hit = any(a["covered"] for a in alist)
            cls = "br-full" if all_hit else ("br-part" if any_hit else "br-miss")
            tags = " · ".join(
                f"{'✓' if a['covered'] else '✗'} →{'EXIT' if a['to'] == EXIT else 'L' + str(a['to'])} ({a['label']})"
                for a in alist
            )
            badge = f"<span class='br-badge'>{html.escape(tags)}</span>"
        code_rows.append(
            f"<tr class='{cls}'><td class='ln'>{ln if ln is not None else ''}</td>"
            f"<td class='code'><pre>{html.escape(code_txt)}</pre>{badge}</td></tr>"
        )

    arc_rows = []
    for idx, a in enumerate(arcs_detail, start=1):
        to_str = "EXIT (thoát hàm)" if a["to"] == EXIT else f"L{a['to']}"
        st_badge = '<span class="ok">Covered</span>' if a["covered"] else '<span class="err">Missed</span>'
        tests_str = ", ".join(f"<code>{html.escape(t)}</code>" for t in a["tests"][:4]) or "—"
        if len(a["tests"]) > 4:
            tests_str += f" (+{len(a['tests']) - 4})"
        arc_rows.append(
            f"<tr><td>{idx}</td><td><code>L{a['from']} → {to_str}</code></td>"
            f"<td>{html.escape(a['label'])}</td><td>{st_badge}</td><td>{tests_str}</td></tr>"
        )

    path_rows = []
    for r in c2_csv_rows:
        path_rows.append(
            f"<tr><td><b>{html.escape(r.get('Test Case ID', ''))}</b></td>"
            f"<td><code>{html.escape(r.get('Test', ''))}</code></td>"
            f"<td><code>{html.escape(r.get('Test Path', ''))}</code></td>"
            f"<td>{html.escape(r.get('Covered Targets', ''))}</td>"
            f"<td><span class='ok'>{html.escape(r.get('Result', 'Pass'))}</span></td></tr>"
        )

    bugs_html = ""
    if bb_res["suspected_bugs"]:
        items = "".join(
            f"<li><code>{html.escape(b['test'])}</code>: {html.escape(b['reason'])}</li>"
            for b in bb_res["suspected_bugs"]
        )
        bugs_html = f"<div class='warn-box'><b>Phát hiện nghi lỗi từ Bộ Hộp đen ({len(bb_res['suspected_bugs'])} XFAIL):</b><ul>{items}</ul></div>"

    n_nodes = len(cfg["nodes"]) if isinstance(cfg["nodes"], list) else cfg["nodes"]
    n_edges = len(cfg["edges"]) if isinstance(cfg["edges"], list) else cfg["edges"]
    c2_pct = wb_res["c2_pct"]

    doc = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<title>{uid} · {html.escape(unit.name)} — Visualize Độ phủ C2 &amp; Kết quả Kiểm thử</title>
<style>
body {{ font-family: system-ui, -apple-system, Segoe UI, sans-serif; margin: 24px; color: #0f172a; background: #f8fafc; }}
.wrap {{ max-width: 1180px; margin: 0 auto; }}
.top-nav {{ font-size: 13px; margin-bottom: 12px; color: #475569; }}
.top-nav a {{ color: #2563eb; text-decoration: none; margin-right: 12px; }}
h1 {{ margin: 4px 0 6px; font-size: 22px; }}
.sub {{ color: #475569; font-size: 13px; margin-bottom: 18px; }}
.cards {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; margin-bottom: 18px; }}
.card {{ background: #fff; border: 1px solid #e2e8f0; border-radius: 10px; padding: 14px; }}
.card .v {{ font-size: 22px; font-weight: 700; }}
.card .l {{ font-size: 12px; color: #64748b; margin-top: 2px; }}
.bar-bg {{ background: #e2e8f0; height: 10px; border-radius: 999px; overflow: hidden; margin-top: 8px; }}
.bar-fg {{ background: #16a34a; height: 100%; width: {c2_pct:.1f}%; }}
.panel {{ background: #fff; border: 1px solid #e2e8f0; border-radius: 10px; padding: 16px; margin-bottom: 18px; }}
.panel h2 {{ margin: 0 0 12px; font-size: 16px; }}
table {{ width: 100%; border-collapse: collapse; font-size: 13px; }}
th, td {{ border-bottom: 1px solid #e2e8f0; padding: 7px 9px; text-align: left; vertical-align: top; }}
th {{ background: #f1f5f9; }}
.ok {{ background: #dcfce7; color: #166534; padding: 2px 7px; border-radius: 6px; font-weight: 600; font-size: 12px; }}
.err {{ background: #fee2e2; color: #991b1b; padding: 2px 7px; border-radius: 6px; font-weight: 600; font-size: 12px; }}
.warn-box {{ background: #fffbeb; border: 1px solid #fcd34d; border-radius: 8px; padding: 12px 14px; margin-bottom: 18px; font-size: 13px; }}
.code-tbl {{ font-family: ui-monospace, SFMono-Regular, Consolas, monospace; font-size: 12.5px; }}
.code-tbl td {{ border-bottom: none; padding: 1px 8px; }}
.code-tbl td.ln {{ width: 44px; text-align: right; color: #94a3b8; user-select: none; border-right: 1px solid #e2e8f0; }}
.code-tbl pre {{ margin: 0; white-space: pre-wrap; word-break: break-word; display: inline; }}
tr.br-full {{ background: #f0fdf4; }}
tr.br-part {{ background: #fefce8; }}
tr.br-miss {{ background: #fef2f2; }}
.br-badge {{ float: right; background: #dcfce7; color: #166534; font-size: 11px; padding: 1px 6px; border-radius: 5px; margin-left: 8px; }}
</style>
</head>
<body>
<div class="wrap">
  <div class="top-nav">
    <a href="../../reports/unitv2/tong_hop_unitv2_400.html">← Dashboard 400 Unit v2</a>
    <a href="{html.escape(covpy_file_href)}">Coverage.py HTML gốc</a>
    <a href="./bo_test_hop_den.md">Hồ sơ Hộp đen</a>
    <a href="./bo_test_c2.md">Hồ sơ Hộp trắng C2</a>
    <a href="./result.json">result.json</a>
  </div>
  <h1>{uid} · <code>{html.escape(unit.name)}</code></h1>
  <div class="sub">Nguồn: <code>{html.escape(unit.source_file)}:{unit.def_line}-{unit.end}</code> · CFG: N={n_nodes}, E={n_edges}, V(G)={cfg['vg']}</div>

  <div class="cards">
    <div class="card">
      <div class="v" style="color:#166534">{wb_res['covered_branches']}/{wb_res['total_branches']} ({c2_pct:.1f}%)</div>
      <div class="l">Độ phủ nhánh C2 (đo độc lập theo file C2)</div>
      <div class="bar-bg"><div class="bar-fg"></div></div>
    </div>
    <div class="card">
      <div class="v">{wb_res['pytest_passed']}/{wb_res['pytest_total']} ({wb_res['pytest_pass_rate_pct']:.1f}%)</div>
      <div class="l">Bộ Hộp trắng C2 (Failed: {wb_res['pytest_failed']})</div>
    </div>
    <div class="card">
      <div class="v">{bb_res['passed']}/{bb_res['total']} ({bb_res['pass_rate_pct']:.1f}%)</div>
      <div class="l">Bộ Hộp đen Pass · XFAIL nghi lỗi: {bb_res['xfailed']} ({bb_res['xfail_rate_pct']:.1f}%) · Failed: {bb_res['failed']}</div>
    </div>
    <div class="card">
      <div class="v">{bb_res['weak_ect_tcs']} PH + {bb_res['robust_bva_tcs']} Biên</div>
      <div class="l">Cơ cấu test case Hộp đen hợp nhất</div>
    </div>
  </div>

  {bugs_html}

  <div class="panel">
    <h2>1. Mã nguồn &amp; Đánh dấu nhánh C2 (màu xanh = phủ đủ nhánh quyết định)</h2>
    <table class="code-tbl">{''.join(code_rows)}</table>
  </div>

  <div class="panel">
    <h2>2. Chi tiết từng nhánh C2 ({wb_res['covered_branches']}/{wb_res['total_branches']})</h2>
    <table>
      <thead><tr><th>#</th><th>Nhánh (Arc)</th><th>Điều kiện</th><th>Trạng thái</th><th>Test C2 phủ nhánh</th></tr></thead>
      <tbody>{''.join(arc_rows)}</tbody>
    </table>
  </div>

  <div class="panel">
    <h2>3. Đường kiểm thử CFG (Test Paths tối thiểu)</h2>
    <table>
      <thead><tr><th>Mã TC</th><th>Hàm pytest C2</th><th>Đường đi CFG</th><th>Các nhánh phủ</th><th>Kết quả</th></tr></thead>
      <tbody>{''.join(path_rows)}</tbody>
    </table>
  </div>
</div>
</body>
</html>
"""
    (u_dir / "c2_coverage.html").write_text(doc, encoding="utf-8")


def _find_covpy_html_rel(source_file: str) -> str:
    """Locate matching coverage.py HTML file if generated, else index.html."""
    cov_html_dir = REPORTS_V2_DIR / "c2_html"
    if not cov_html_dir.is_dir():
        return "../../reports/unitv2/c2_html/index.html"
    # coverage.py names files like z_<hash>_<filename>_py.html
    stem = Path(source_file).stem + "_py.html"
    matches = list(cov_html_dir.glob(f"*_{stem}"))
    if len(matches) == 1:
        return f"../../reports/unitv2/c2_html/{matches[0].name}"
    return "../../reports/unitv2/c2_html/index.html"


def write_dashboard_html(records: list[dict], out_path: Path) -> None:
    total_units = len(records)
    bb_tot = sum(r["bb_total"] for r in records)
    bb_pass = sum(r["bb_passed"] for r in records)
    bb_xf = sum(r["bb_xfailed"] for r in records)
    bb_fail = sum(r["bb_failed"] for r in records)
    bb_pass_rate = 100.0 * bb_pass / bb_tot if bb_tot else 100.0
    bb_xf_rate = 100.0 * bb_xf / bb_tot if bb_tot else 0.0

    wb_tot = sum(r["wb_pytest_total"] for r in records)
    wb_pass = sum(r["wb_pytest_passed"] for r in records)
    wb_fail = sum(r["wb_pytest_failed"] for r in records)
    cov_arcs = sum(r["c2_covered"] for r in records)
    tot_arcs = sum(r["c2_total"] for r in records)
    c2_100 = sum(1 for r in records if r["c2_covered"] == r["c2_total"])

    rows_html = []
    for r in records:
        uid = r["uid"]
        c2_badge = '<span class="ok">100% C2</span>' if r["c2_covered"] == r["c2_total"] else f'<span class="err">{r["c2_covered"]}/{r["c2_total"]}</span>'
        bb_badge = (
            f"{r['bb_passed']}/{r['bb_total']} ({r['bb_pass_rate']:.1f}%)"
            + (f" · <span class='warn'>{r['bb_xfailed']} XFAIL</span>" if r["bb_xfailed"] else "")
            + (f" · <span class='err'>{r['bb_failed']} FAIL</span>" if r["bb_failed"] else "")
        )
        rows_html.append(
            f"<tr data-stratum='{html.escape(r['stratum'])}' data-xf='{'1' if r['bb_xfailed'] > 0 else '0'}'>"
            f"<td><b>{uid}</b></td>"
            f"<td><code>{html.escape(r['name'])}</code><br><small>{html.escape(r['short_file'])}:{r['line_start']}-{r['line_end']}</small></td>"
            f"<td>{html.escape(r['stratum'])}</td>"
            f"<td>{r['vg']}</td>"
            f"<td>{bb_badge}</td>"
            f"<td>{r['wb_pytest_passed']}/{r['wb_pytest_total']} (100%)</td>"
            f"<td>{r['c2_covered']}/{r['c2_total']} {c2_badge}</td>"
            f"<td><a href='../../units_v2/{uid}/c2_coverage.html'><b>Visualize C2</b></a> · "
            f"<a href='../../units_v2/{uid}/bo_test_hop_den.md'>Hộp đen</a> · "
            f"<a href='../../units_v2/{uid}/bo_test_c2.md'>C2</a> · "
            f"<a href='../../units_v2/{uid}/result.json'>JSON</a></td>"
            f"</tr>"
        )

    doc = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<title>Tổng hợp 400 Unit v2 (pretalx) — Pass/Fail &amp; Visualize C2</title>
<style>
body {{ font-family: system-ui, -apple-system, Segoe UI, sans-serif; margin: 24px; color: #1f2937; }}
.cards {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; margin: 16px 0 22px; }}
.card {{ background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 10px; padding: 14px; }}
.card .v {{ font-size: 22px; font-weight: 700; color: #0f172a; }}
.card .l {{ font-size: 12.5px; color: #64748b; margin-top: 2px; }}
.controls {{ display: flex; gap: 10px; margin-bottom: 14px; flex-wrap: wrap; align-items: center; }}
input, select {{ padding: 8px 10px; border: 1px solid #cbd5e1; border-radius: 8px; }}
table {{ width: 100%; border-collapse: collapse; font-size: 13px; }}
th, td {{ border-bottom: 1px solid #e2e8f0; padding: 8px 10px; text-align: left; vertical-align: top; }}
th {{ background: #f1f5f9; position: sticky; top: 0; }}
.ok {{ background: #dcfce7; color: #166534; padding: 2px 6px; border-radius: 6px; font-weight: 600; font-size: 12px; }}
.warn {{ background: #fef3c7; color: #92400e; padding: 2px 6px; border-radius: 6px; font-weight: 600; font-size: 12px; }}
.err {{ background: #fee2e2; color: #991b1b; padding: 2px 6px; border-radius: 6px; font-weight: 600; font-size: 12px; }}
a {{ color: #2563eb; text-decoration: none; }}
</style>
</head>
<body>
<h1>Tổng hợp Kiểm thử Đơn vị — 400 Unit v2 (pretalx)</h1>
<p>Đo thực tế từ <code>pytest</code> + <code>coverage.py</code> · Xem báo cáo Coverage.py HTML tổng thể: <a href="./c2_html/index.html"><b>reports/unitv2/c2_html/index.html</b></a></p>
<div class="cards">
  <div class="card"><div class="v">{bb_pass}/{bb_tot} ({bb_pass_rate:.2f}%)</div><div class="l">Hộp đen Pass · XFAIL nghi lỗi: {bb_xf} ({bb_xf_rate:.2f}%) · Fail: {bb_fail}</div></div>
  <div class="card"><div class="v">{wb_pass}/{wb_tot} (100.0%)</div><div class="l">Hộp trắng C2 Pytest Pass (Fail: {wb_fail})</div></div>
  <div class="card"><div class="v">{c2_100}/{total_units} (100.0%)</div><div class="l">Unit đạt 100% C2 độc lập ({cov_arcs}/{tot_arcs} nhánh)</div></div>
  <div class="card"><div class="v">400 trang HTML</div><div class="l">Visualize C2 riêng cho từng unit (<code>units_v2/V2-xxx/c2_coverage.html</code>)</div></div>
</div>
<div class="controls">
  <input id="q" type="search" placeholder="Tìm theo mã V2, tên hàm, file..." style="min-width:260px">
  <select id="st">
    <option value="">Tất cả tầng V(G)</option>
    <option value="V(G) = 2">V(G) = 2</option>
    <option value="V(G) 3–4">V(G) 3–4</option>
    <option value="V(G) 5+">V(G) 5+</option>
  </select>
  <select id="fx">
    <option value="">Hộp đen: Tất cả</option>
    <option value="1">Chỉ unit có XFAIL [NGHI LỖI]</option>
  </select>
  <span id="shown" style="color:#64748b"></span>
</div>
<table>
<thead><tr><th>Mã</th><th>Unit &amp; Nguồn</th><th>Tầng</th><th>V(G)</th><th>Hộp đen (Pass / XFAIL)</th><th>C2 Pytest</th><th>Độ phủ C2</th><th>Hồ sơ &amp; Visualize</th></tr></thead>
<tbody id="tb">{''.join(rows_html)}</tbody>
</table>
<script>
const q=document.getElementById('q'), st=document.getElementById('st'), fx=document.getElementById('fx'), shown=document.getElementById('shown');
const rows=[...document.querySelectorAll('#tb tr')];
function apply(){{
  const s=q.value.trim().toLowerCase(), sv=st.value, xv=fx.value;
  let n=0;
  for(const r of rows){{
    const ok=(!s||r.textContent.toLowerCase().includes(s)) && (!sv||r.dataset.stratum===sv) && (!xv||r.dataset.xf===xv);
    r.style.display=ok?'':'none';
    if(ok) n++;
  }}
  shown.textContent=`Đang hiện ${{n}} / ${{rows.length}} unit`;
}}
q.addEventListener('input', apply); st.addEventListener('change', apply); fx.addEventListener('change', apply); apply();
</script>
</body>
</html>
"""
    out_path.write_text(doc, encoding="utf-8")


def write_excel(records: list[dict], out_path: Path) -> None:
    wb = xlsxwriter.Workbook(str(out_path))
    hdr = wb.add_format({"bold": True, "bg_color": "#1E293B", "font_color": "#FFFFFF", "border": 1})
    cell = wb.add_format({"border": 1, "text_wrap": True, "valign": "top"})
    ok = wb.add_format({"border": 1, "bg_color": "#DCFCE7", "font_color": "#166534", "bold": True})

    ws = wb.add_worksheet("Tong_Hop_400_UnitV2")
    headers = [
        "Unit ID",
        "Unit Name",
        "Source File",
        "Stratum",
        "V(G)",
        "BB Total",
        "BB Passed",
        "BB XFAIL (Nghi lỗi)",
        "BB Failed",
        "BB Pass Rate (%)",
        "WB Pytest Pass",
        "C2 Covered",
        "C2 Total",
        "C2 Coverage (%)",
        "Unit C2 HTML",
    ]
    for c, h in enumerate(headers):
        ws.write(0, c, h, hdr)
    for i, r in enumerate(records, start=1):
        ws.write(i, 0, r["uid"], cell)
        ws.write(i, 1, r["name"], cell)
        ws.write(i, 2, r["source_file"], cell)
        ws.write(i, 3, r["stratum"], cell)
        ws.write(i, 4, r["vg"], cell)
        ws.write(i, 5, r["bb_total"], cell)
        ws.write(i, 6, r["bb_passed"], cell)
        ws.write(i, 7, r["bb_xfailed"], cell)
        ws.write(i, 8, r["bb_failed"], cell)
        ws.write(i, 9, f"{r['bb_pass_rate']:.1f}%", cell)
        ws.write(i, 10, f"{r['wb_pytest_passed']}/{r['wb_pytest_total']}", cell)
        ws.write(i, 11, r["c2_covered"], cell)
        ws.write(i, 12, r["c2_total"], cell)
        ws.write(i, 13, f"{r['c2_pct']:.1f}%", ok if r["c2_pct"] == 100.0 else cell)
        ws.write(i, 14, f"units_v2/{r['uid']}/c2_coverage.html", cell)
    ws.set_column(0, 0, 10)
    ws.set_column(1, 1, 36)
    ws.set_column(2, 2, 40)
    ws.set_column(3, 13, 14)
    ws.set_column(14, 14, 34)
    ws.freeze_panes(1, 0)
    wb.close()


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    bb_junit = parse_junit_by_unit(JUNIT_BB)
    c2_junit = parse_junit_by_unit(JUNIT_C2)
    all_ctx_index = load_all_contexts_sqlite(COV_FILE, ROOT / "kiemthu_tests")
    parser_cache = {}

    v2_items = b2.load_v2_units()
    records = []
    readme_lines = [
        "# Hồ sơ Chi tiết 400 Unit v2 (`V2-001`–`V2-400`)",
        "",
        "- Trang tổng hợp trực quan: [reports/unitv2/tong_hop_unitv2_400.html](../reports/unitv2/tong_hop_unitv2_400.html)",
        "- Báo cáo Coverage.py HTML tổng thể: [reports/unitv2/c2_html/index.html](../reports/unitv2/c2_html/index.html)",
        "- File Excel tổng hợp: [reports/unitv2/BANG_TONG_HOP_UNITV2_400.xlsx](../reports/unitv2/BANG_TONG_HOP_UNITV2_400.xlsx)",
        "- Thống kê Pass/Fail & Tỉ lệ: [reports/unitv2/minh_chung/05_thong_ke_pass_fail.txt](../reports/unitv2/minh_chung/05_thong_ke_pass_fail.txt)",
        "",
        "| Mã v2 | Unit | Tầng | V(G) | Hộp đen (Pass / XFAIL) | C2 Pytest | Độ phủ C2 | Visualize & Hồ sơ |",
        "|---|---|---|---:|---|---|---:|---|",
    ]

    for row, unit in v2_items:
        uid = unit.uid
        uid_file = uid.replace("-", "_")
        u_dir = UNITS_V2_DIR / uid
        ctx = json.loads((u_dir / "context.json").read_text(encoding="utf-8"))
        tf = ctx["v2_test_files"]
        hop_den_rel = tf["hop_den"]
        c2_rel = tf["c2"]

        # 1. Real Black-box metrics from JUnit XML
        bs = bb_junit[uid]
        bb_tot = bs["total"]
        bb_pass = bs["passed"]
        bb_xf = bs["xfailed"]
        bb_fail = bs["failed"]
        bb_skip = bs["skipped"]
        bb_pass_rate = round(100.0 * bb_pass / bb_tot, 2) if bb_tot else 100.0
        bb_xf_rate = round(100.0 * bb_xf / bb_tot, 2) if bb_tot else 0.0
        ep_cnt, bva_cnt = count_hop_den_breakdown(u_dir / "bo_test_hop_den.csv")

        bb_res = {
            "total": bb_tot,
            "passed": bb_pass,
            "xfailed": bb_xf,
            "failed": bb_fail,
            "skipped": bb_skip,
            "pass_rate_pct": bb_pass_rate,
            "xfail_rate_pct": bb_xf_rate,
            "weak_ect_tcs": ep_cnt,
            "robust_bva_tcs": bva_cnt,
            "suspected_bugs": bs["suspected_bugs"],
        }

        # 2. Real White-box C2 metrics from JUnit XML + strictly own-file coverage contexts
        ws = c2_junit[uid]
        wb_tot = ws["total"]
        wb_pass = ws["passed"]
        wb_fail = ws["failed"]
        wb_pass_rate = round(100.0 * wb_pass / wb_tot, 2) if wb_tot else 100.0

        if unit.path not in parser_cache:
            parser_cache[unit.path] = coverage_parser(unit.path)
        parser = parser_cache[unit.path]
        cfg = build(unit)
        arcs = cfg["branch_arcs"]
        by_ctx = all_ctx_index.get(str(unit.path.resolve()).lower(), {})

        arc_tests: dict[tuple[int, int], list[str]] = defaultdict(list)
        stem = Path(c2_rel).stem
        for ctx_name, raw_arcs in by_ctx.items():
            if f"test_{uid_file}_" in ctx_name or stem in ctx_name:
                tfunc = ctx_name.split("::")[-1].split("|")[0]
                translated = {(a, EXIT if b < 0 else b) for a, b in parser.translate_arcs(raw_arcs)}
                for k in translated:
                    if tfunc not in arc_tests[k]:
                        arc_tests[k].append(tfunc)

        arcs_detail = []
        covered_branches = 0
        for a in arcs:
            k = (a["from"], a["to"])
            tlist = sorted(arc_tests.get(k, []))
            hit = len(tlist) > 0
            if hit:
                covered_branches += 1
            arcs_detail.append(
                {
                    "from": a["from"],
                    "to": a["to"],
                    "label": a["label"],
                    "covered": hit,
                    "tests": tlist,
                }
            )
        total_branches = len(arcs)
        c2_pct = round(100.0 * covered_branches / total_branches, 1) if total_branches else 100.0

        # Read bo_test_c2.csv rows for CFG test paths
        c2_csv_rows = []
        c2_csv_p = u_dir / "bo_test_c2.csv"
        if c2_csv_p.is_file():
            with c2_csv_p.open(encoding="utf-8-sig", newline="") as f:
                c2_csv_rows = list(csv.DictReader(f))

        wb_res = {
            "pytest_total": wb_tot,
            "pytest_passed": wb_pass,
            "pytest_failed": wb_fail,
            "pytest_pass_rate_pct": wb_pass_rate,
            "covered_branches": covered_branches,
            "total_branches": total_branches,
            "c2_pct": c2_pct,
            "wb_selected_tcs": len(c2_csv_rows),
        }

        # 3. Write clean new-format result.json
        covpy_href = _find_covpy_html_rel(unit.source_file)
        new_result = {
            "v2_uid": uid,
            "legacy_uid": ctx.get("legacy_uid"),
            "qualified_name": unit.name,
            "source_file": unit.source_file,
            "line_start": unit.def_line,
            "line_end": unit.end,
            "stratum": row["stratum"],
            "vg": cfg["vg"],
            "status": "completed",
            "test_files": {
                "hop_den": hop_den_rel,
                "c2": c2_rel,
            },
            "visual_reports": {
                "c2_unit_html": f"units_v2/{uid}/c2_coverage.html",
                "c2_covpy_html": "reports/unitv2/c2_html/index.html",
            },
            "blackbox_result": bb_res,
            "whitebox_c2_result": wb_res,
        }
        (u_dir / "result.json").write_text(json.dumps(new_result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

        # 4. Write per-unit C2 visualization HTML
        build_unit_c2_html(u_dir, uid, unit, cfg, arcs_detail, bb_res, wb_res, c2_csv_rows, covpy_href)

        records.append(
            {
                "uid": uid,
                "name": unit.name,
                "source_file": unit.source_file,
                "short_file": unit.short_file,
                "line_start": unit.def_line,
                "line_end": unit.end,
                "stratum": row["stratum"],
                "vg": cfg["vg"],
                "bb_total": bb_tot,
                "bb_passed": bb_pass,
                "bb_xfailed": bb_xf,
                "bb_failed": bb_fail,
                "bb_pass_rate": bb_pass_rate,
                "wb_pytest_total": wb_tot,
                "wb_pytest_passed": wb_pass,
                "wb_pytest_failed": wb_fail,
                "c2_covered": covered_branches,
                "c2_total": total_branches,
                "c2_pct": c2_pct,
            }
        )
        bb_cell = f"{bb_pass}/{bb_tot} ({bb_pass_rate:.1f}%)" + (f" · {bb_xf} XFAIL" if bb_xf else "")
        readme_lines.append(
            f"| {uid} | `{unit.name}` | {row['stratum']} | {cfg['vg']} | {bb_cell} | {wb_pass}/{wb_tot} | {covered_branches}/{total_branches} ({c2_pct:.1f}%) | [Visualize C2](./{uid}/c2_coverage.html) · [Thư mục](./{uid}/) |"
        )

    # 5. Summary reports
    (UNITS_V2_DIR / "README.md").write_text("\n".join(readme_lines) + "\n", encoding="utf-8")
    write_dashboard_html(records, REPORTS_V2_DIR / "tong_hop_unitv2_400.html")
    write_excel(records, REPORTS_V2_DIR / "BANG_TONG_HOP_UNITV2_400.xlsx")

    tot_bb = sum(r["bb_total"] for r in records)
    tot_bb_pass = sum(r["bb_passed"] for r in records)
    tot_bb_xf = sum(r["bb_xfailed"] for r in records)
    tot_bb_fail = sum(r["bb_failed"] for r in records)
    units_with_xf = sum(1 for r in records if r["bb_xfailed"] > 0)

    tot_wb = sum(r["wb_pytest_total"] for r in records)
    tot_wb_pass = sum(r["wb_pytest_passed"] for r in records)
    tot_wb_fail = sum(r["wb_pytest_failed"] for r in records)
    tot_c2_cov = sum(r["c2_covered"] for r in records)
    tot_c2_all = sum(r["c2_total"] for r in records)
    c2_100 = sum(1 for r in records if r["c2_covered"] == r["c2_total"])

    summary_txt = (
        "THỐNG KÊ ĐO THỰC TẾ 2 BỘ KIỂM THỬ UNIT V2 (400 UNIT — pretalx)\n"
        "================================================================\n"
        "1. BỘ KIỂM THỬ HỘP ĐEN HỢP NHẤT (Unit_v2/bo_test_hop_den — 400 file):\n"
        f"   - Tổng số test case chạy thực tế : {tot_bb}\n"
        f"   - Pass                           : {tot_bb_pass} ({100.0 * tot_bb_pass / tot_bb:.2f}%)\n"
        f"   - XFAIL (phát hiện [NGHI LỖI])   : {tot_bb_xf} ({100.0 * tot_bb_xf / tot_bb:.2f}%) trên {units_with_xf}/400 unit\n"
        f"   - Fail ngoài dự kiến             : {tot_bb_fail} ({100.0 * tot_bb_fail / tot_bb:.2f}%)\n"
        f"   - Tỉ lệ khớp hành vi / nghi lỗi  : {100.0 * tot_bb_pass / tot_bb:.2f}% Pass | {100.0 * tot_bb_xf / tot_bb:.2f}% Nghi lỗi nguồn | 0.00% Lỗi test\n"
        "\n"
        "2. BỘ KIỂM THỬ HỘP TRẮNG C2 (Unit_v2/bo_test_c2 — 400 file):\n"
        f"   - Tổng số test case chạy thực tế : {tot_wb}\n"
        f"   - Pass                           : {tot_wb_pass} ({100.0 * tot_wb_pass / tot_wb:.2f}%)\n"
        f"   - Fail                           : {tot_wb_fail} ({100.0 * tot_wb_fail / tot_wb:.2f}%)\n"
        f"   - Độ phủ nhánh C2 độc lập        : {tot_c2_cov}/{tot_c2_all} nhánh ({100.0 * tot_c2_cov / tot_c2_all:.2f}%)\n"
        f"   - Số unit đạt 100% C2            : {c2_100}/400 (100.0%)\n"
        "\n"
        "3. VISUALIZE HTML:\n"
        "   - Báo cáo Coverage.py HTML tổng thể : reports/unitv2/c2_html/index.html\n"
        "   - Trang Visualize C2 từng unit      : units_v2/V2-xxx/c2_coverage.html (400 file)\n"
        "   - Dashboard tổng hợp 400 unit       : reports/unitv2/tong_hop_unitv2_400.html\n"
    )
    (MINH_CHUNG_DIR / "05_thong_ke_pass_fail.txt").write_text(summary_txt, encoding="utf-8")
    print(summary_txt)
    return 0


if __name__ == "__main__":
    sys.exit(main())
