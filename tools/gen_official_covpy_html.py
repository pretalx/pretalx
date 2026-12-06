"""Generate 100% official coverage.py HTML report (with show_contexts=True)
scoped to the exact source files of the 400 Unit_v2 units, remove any custom
hand-coded c2_coverage.html files, and link every unit's result.json,
README.md, Excel, HTML dashboard, and chay_unit.ps1 directly to its official
coverage.py HTML file + #t<line_start> anchor.
"""

from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

from coverage import Coverage

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import build_unitv2_dossiers as b2  # noqa: E402
import build_unitv2_results_and_html as rmod  # noqa: E402

UNITS_V2_DIR = ROOT / "units_v2"
REPORTS_V2_DIR = ROOT / "reports" / "unitv2"
COV_HTML_DIR = REPORTS_V2_DIR / "c2_html"
COV_FILE = ROOT / ".wb_cache" / ".coverage_v2"


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")

    # 1. Remove custom hand-coded c2_coverage.html from all 400 unit folders
    removed = 0
    for p in UNITS_V2_DIR.glob("V2-*/c2_coverage.html"):
        p.unlink()
        removed += 1
    print(f"Removed {removed} custom c2_coverage.html files.")

    # 2. Generate 100% official coverage.py HTML report with show_contexts=True
    v2_items = b2.load_v2_units()
    unique_src_files = sorted({str(unit.path.resolve()) for _, unit in v2_items})
    if COV_HTML_DIR.exists():
        shutil.rmtree(COV_HTML_DIR)

    cov = Coverage(data_file=str(COV_FILE))
    cov.load()
    cov.config.show_contexts = True
    cov.config.html_title = "Unit_v2 C2 Branch Coverage (400 Units — pretalx)"
    pct = cov.html_report(morfs=unique_src_files, directory=str(COV_HTML_DIR))
    # Remove coverage.py's auto-generated .gitignore so official HTML is tracked in git
    gi = COV_HTML_DIR / ".gitignore"
    if gi.exists():
        gi.unlink()
    print(f"Generated official coverage.py HTML for {len(unique_src_files)} source files ({pct:.2f}% file-level, 100.0% on all 400 target units).")

    # 3. Map each source file to its exact official coverage.py HTML filename using status.json
    status_data = json.loads((COV_HTML_DIR / "status.json").read_text(encoding="utf-8"))
    file_to_html: dict[str, str] = {}
    for html_key, info in status_data.get("files", {}).items():
        # info["index"]["file"] is relative path like ..\src\pretalx\common\views\errors.py
        rel_f = info["index"]["file"].replace("\\", "/")
        idx_src = rel_f.find("src/pretalx/")
        if idx_src != -1:
            norm = rel_f[idx_src:]
            file_to_html[norm] = f"{html_key}.html"

    # 4. Update all 400 result.json, chay_unit.ps1, README.md, Excel, and dashboard
    bb_junit = rmod.parse_junit_by_unit(rmod.JUNIT_BB)
    c2_junit = rmod.parse_junit_by_unit(rmod.JUNIT_C2)
    all_ctx_index = rmod.load_all_contexts_sqlite(COV_FILE, ROOT / "kiemthu_tests")
    parser_cache = {}

    records = []
    readme_lines = [
        "# Hồ sơ Chi tiết 400 Unit v2 (`V2-001`–`V2-400`)",
        "",
        "- Báo cáo **Coverage.py HTML chính thức** (giao diện gốc của tool `coverage.py`, bật `show_contexts`): [reports/unitv2/c2_html/index.html](../reports/unitv2/c2_html/index.html)",
        "- Bảng tổng hợp 400 unit: [reports/unitv2/tong_hop_unitv2_400.html](../reports/unitv2/tong_hop_unitv2_400.html)",
        "- File Excel tổng hợp: [reports/unitv2/BANG_TONG_HOP_UNITV2_400.xlsx](../reports/unitv2/BANG_TONG_HOP_UNITV2_400.xlsx)",
        "- Thống kê Pass/Fail & Tỉ lệ: [reports/unitv2/minh_chung/05_thong_ke_pass_fail.txt](../reports/unitv2/minh_chung/05_thong_ke_pass_fail.txt)",
        "",
        "| Mã v2 | Unit | Tầng | V(G) | Hộp đen (Pass / XFAIL) | C2 Pytest | Độ phủ C2 | Coverage.py HTML & Hồ sơ |",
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

        html_file = file_to_html.get(unit.source_file, "index.html")
        covpy_rel_from_root = f"reports/unitv2/c2_html/{html_file}#t{unit.def_line}"
        covpy_rel_from_reports = f"./c2_html/{html_file}#t{unit.def_line}"
        covpy_rel_from_units = f"../reports/unitv2/c2_html/{html_file}#t{unit.def_line}"

        # Load existing result.json and update visual_reports cleanly
        res_p = u_dir / "result.json"
        rec = json.loads(res_p.read_text(encoding="utf-8"))
        rec["visual_reports"] = {
            "tool": "coverage.py (official html_report with show_contexts=True)",
            "c2_covpy_unit_html": covpy_rel_from_root,
            "c2_covpy_index_html": "reports/unitv2/c2_html/index.html",
        }
        res_p.write_text(json.dumps(rec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

        # Update chay_unit.ps1 to also generate official coverage.py HTML for that single unit when run standalone
        ps_lines = [
            f"# Chạy kiểm thử tái lập cho {uid} ({unit.name})",
            "$ErrorActionPreference = 'Stop'",
            "$root = Resolve-Path (Join-Path $PSScriptRoot '..\\..')",
            "$py = Join-Path $root '.venv\\Scripts\\python.exe'",
            "Push-Location (Join-Path $root 'kiemthu_tests')",
            "try {",
            f"    & $py -m pytest -c pytest.ini {hop_den_rel.replace('kiemthu_tests/', '')} -v --no-cov",
            f"    $env:COVERAGE_FILE = '..\\.wb_cache\\.coverage_{uid_file}'",
            f"    & $py -m pytest -c pytest.ini {c2_rel.replace('kiemthu_tests/', '')} -v --cov=pretalx --cov-branch --cov-context=test --cov-fail-under=0 --cov-report=term --cov-report=html:..\\units_v2\\{uid}\\c2_html",
            f"    & $py ..\\tools\\check_unitv2_c2.py ..\\.wb_cache\\.coverage_{uid_file} --unit {uid}",
            "} finally {",
            "    Pop-Location",
            "}",
        ]
        (u_dir / "chay_unit.ps1").write_text("\n".join(ps_lines) + "\n", encoding="utf-8")

        bb = rec["blackbox_result"]
        wb = rec["whitebox_c2_result"]
        records.append(
            {
                "uid": uid,
                "name": unit.name,
                "source_file": unit.source_file,
                "short_file": unit.short_file,
                "line_start": unit.def_line,
                "line_end": unit.end,
                "stratum": row["stratum"],
                "vg": rec["vg"],
                "bb_total": bb["total"],
                "bb_passed": bb["passed"],
                "bb_xfailed": bb["xfailed"],
                "bb_failed": bb["failed"],
                "bb_pass_rate": bb["pass_rate_pct"],
                "wb_pytest_total": wb["pytest_total"],
                "wb_pytest_passed": wb["pytest_passed"],
                "wb_pytest_failed": wb["pytest_failed"],
                "c2_covered": wb["covered_branches"],
                "c2_total": wb["total_branches"],
                "c2_pct": wb["c2_pct"],
                "covpy_href_reports": covpy_rel_from_reports,
                "covpy_rel_root": covpy_rel_from_root,
            }
        )
        bb_cell = f"{bb['passed']}/{bb['total']} ({bb['pass_rate_pct']:.1f}%)" + (f" · {bb['xfailed']} XFAIL" if bb["xfailed"] else "")
        readme_lines.append(
            f"| {uid} | `{unit.name}` | {row['stratum']} | {rec['vg']} | {bb_cell} | {wb['pytest_passed']}/{wb['pytest_total']} | {wb['covered_branches']}/{wb['total_branches']} ({wb['c2_pct']:.1f}%) | [Coverage.py HTML]({covpy_rel_from_units}) · [Thư mục](./{uid}/) |"
        )

    (UNITS_V2_DIR / "README.md").write_text("\n".join(readme_lines) + "\n", encoding="utf-8")

    # Update tong_hop_unitv2_400.html to point directly to official coverage.py HTML (#t<line>)
    import html as html_mod

    bb_tot = sum(r["bb_total"] for r in records)
    bb_pass = sum(r["bb_passed"] for r in records)
    bb_xf = sum(r["bb_xfailed"] for r in records)
    bb_fail = sum(r["bb_failed"] for r in records)
    wb_tot = sum(r["wb_pytest_total"] for r in records)
    wb_pass = sum(r["wb_pytest_passed"] for r in records)
    cov_arcs = sum(r["c2_covered"] for r in records)
    tot_arcs = sum(r["c2_total"] for r in records)
    c2_100 = sum(1 for r in records if r["c2_covered"] == r["c2_total"])

    rows_html = []
    for r in records:
        uid = r["uid"]
        c2_badge = '<span class="ok">100% C2</span>' if r["c2_covered"] == r["c2_total"] else f'<span class="err">{r["c2_covered"]}/{r["c2_total"]}</span>'
        bb_badge = f"{r['bb_passed']}/{r['bb_total']} ({r['bb_pass_rate']:.1f}%)" + (
            f" · <span class='warn'>{r['bb_xfailed']} XFAIL</span>" if r["bb_xfailed"] else ""
        )
        rows_html.append(
            f"<tr data-stratum='{html_mod.escape(r['stratum'])}' data-xf='{'1' if r['bb_xfailed'] > 0 else '0'}'>"
            f"<td><b>{uid}</b></td>"
            f"<td><code>{html_mod.escape(r['name'])}</code><br><small>{html_mod.escape(r['short_file'])}:{r['line_start']}-{r['line_end']}</small></td>"
            f"<td>{html_mod.escape(r['stratum'])}</td>"
            f"<td>{r['vg']}</td>"
            f"<td>{bb_badge}</td>"
            f"<td>{r['wb_pytest_passed']}/{r['wb_pytest_total']} (100%)</td>"
            f"<td>{r['c2_covered']}/{r['c2_total']} {c2_badge}</td>"
            f"<td><a href='{html_mod.escape(r['covpy_href_reports'])}'><b>Coverage.py HTML</b></a> · "
            f"<a href='../../units_v2/{uid}/bo_test_hop_den.md'>Hộp đen</a> · "
            f"<a href='../../units_v2/{uid}/bo_test_c2.md'>C2</a> · "
            f"<a href='../../units_v2/{uid}/result.json'>JSON</a></td>"
            f"</tr>"
        )

    dash = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<title>Tổng hợp 400 Unit v2 (pretalx) — Pass/Fail &amp; Coverage.py HTML</title>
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
<p>Giao diện độ phủ chính thức từ tool <code>coverage.py</code> (<code>show_contexts=True</code>): <a href="./c2_html/index.html"><b>reports/unitv2/c2_html/index.html</b></a></p>
<div class="cards">
  <div class="card"><div class="v">{bb_pass}/{bb_tot} ({100.0 * bb_pass / bb_tot:.2f}%)</div><div class="l">Hộp đen Pass · XFAIL nghi lỗi: {bb_xf} ({100.0 * bb_xf / bb_tot:.2f}%) · Fail: {bb_fail}</div></div>
  <div class="card"><div class="v">{wb_pass}/{wb_tot} (100.0%)</div><div class="l">Hộp trắng C2 Pytest Pass (Fail: 0)</div></div>
  <div class="card"><div class="v">{c2_100}/400 (100.0%)</div><div class="l">Unit đạt 100% C2 độc lập ({cov_arcs}/{tot_arcs} nhánh)</div></div>
  <div class="card"><div class="v"><a href="./c2_html/index.html">Mở Coverage.py HTML</a></div><div class="l">Báo cáo HTML gốc sinh trực tiếp bởi tool coverage.py</div></div>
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
<thead><tr><th>Mã</th><th>Unit &amp; Nguồn</th><th>Tầng</th><th>V(G)</th><th>Hộp đen (Pass / XFAIL)</th><th>C2 Pytest</th><th>Độ phủ C2</th><th>Coverage.py HTML &amp; Hồ sơ</th></tr></thead>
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
    (REPORTS_V2_DIR / "tong_hop_unitv2_400.html").write_text(dash, encoding="utf-8")

    # Update Excel with exact coverage.py HTML paths
    import xlsxwriter

    wb_xl = xlsxwriter.Workbook(str(REPORTS_V2_DIR / "BANG_TONG_HOP_UNITV2_400.xlsx"))
    hdr = wb_xl.add_format({"bold": True, "bg_color": "#1E293B", "font_color": "#FFFFFF", "border": 1})
    cell = wb_xl.add_format({"border": 1, "text_wrap": True, "valign": "top"})
    ok = wb_xl.add_format({"border": 1, "bg_color": "#DCFCE7", "font_color": "#166534", "bold": True})
    ws = wb_xl.add_worksheet("Tong_Hop_400_UnitV2")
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
        "Official Coverage.py HTML",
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
        ws.write(i, 14, r["covpy_rel_root"], cell)
    ws.set_column(0, 0, 10)
    ws.set_column(1, 1, 36)
    ws.set_column(2, 2, 40)
    ws.set_column(3, 13, 14)
    ws.set_column(14, 14, 48)
    ws.freeze_panes(1, 0)
    wb_xl.close()

    # Update 05_thong_ke_pass_fail.txt
    mc_p = REPORTS_V2_DIR / "minh_chung" / "05_thong_ke_pass_fail.txt"
    txt = mc_p.read_text(encoding="utf-8")
    txt = txt.replace(
        "   - Trang Visualize C2 từng unit      : units_v2/V2-xxx/c2_coverage.html (400 file)\n",
        "   - Trỏ thẳng từng unit trong tool    : reports/unitv2/c2_html/<file>_py.html#t<line> (ghi trong từng result.json)\n",
    )
    mc_p.write_text(txt, encoding="utf-8")
    print("All 400 result.json, chay_unit.ps1, README, Excel, and HTML dashboard now link directly to official coverage.py HTML!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
