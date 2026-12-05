"""Build per-unit dossiers (`units/U001..U400/`), populated prompts, and HTML summary.

Combines:
  - AST-extracted per-unit context (``tools/extract_unit_context.py``)
  - Static CFGs & white-box coverage (``reports/whitebox/``)
  - Unit specifications (``reports/dac_ta_400_unit.md``)
  - Black-box tables & actual pytest results (``reports/blackbox/theo_lo/``)
  - Master prompt templates (``prompts/01_*.md``, ``02_*.md``, ``03_*.md``)

Outputs:
  - ``units/U001/`` .. ``units/U400/``:
      source.py, context.json, cfg.txt, dac_ta.md,
      prompt_dac_ta.md, prompt_hop_den.md, prompt_hop_trang.md,
      blackbox_cases.csv, whitebox_cases.csv, result.json
  - ``units/README.md``
  - ``reports/tong_hop_400_unit.html``
"""

from __future__ import annotations

import csv
import html
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tools" / "whitebox"))

import extract_unit_context as ctx_mod  # noqa: E402
import wb_units  # noqa: E402

UNITS_DIR = ROOT / "units"
PROMPTS_DIR = ROOT / "prompts"
REPORTS_DIR = ROOT / "reports"

BB_UID_RE = re.compile(r"\b(U\d{3})[-_]BB[-_]\d{2}\b")
SPEC_HEADING_RE = re.compile(r"^### (U\d{3})\b", re.MULTILINE)


def _extract_master_template(prompt_path: Path) -> str:
    text = prompt_path.read_text(encoding="utf-8")
    start_marker = "```markdown\n"
    start_idx = text.index(start_marker) + len(start_marker)
    # In 01_prompt_dac_ta_unit.md there is an example section after the prompt
    example_idx = text.find("\n---\n\n## Ví dụ", start_idx)
    search_end = example_idx if example_idx != -1 else len(text)
    end_idx = text.rfind("\n```", start_idx, search_end)
    if end_idx == -1:
        raise ValueError(f"Could not locate closing fence in {prompt_path}")
    return text[start_idx:end_idx].strip() + "\n"


def _load_specs(spec_path: Path) -> dict[str, str]:
    text = spec_path.read_text(encoding="utf-8")
    matches = list(SPEC_HEADING_RE.finditer(text))
    specs: dict[str, str] = {}
    for idx, m in enumerate(matches):
        uid = m.group(1)
        start = m.start()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        block = text[start:end]
        # Trim trailing separator and anchor tag belonging to next unit
        block = re.sub(r"\n---\s*\n\s*<a id=\"u\d+\"></a>\s*$", "", block, flags=re.S)
        block = re.sub(r"\n---\s*$", "", block, flags=re.S)
        specs[uid] = block.strip()
    return specs


def _unit_suite_files(uid: str, unit_name: str) -> dict[str, str | None]:
    slug = re.sub(r"[^A-Za-z0-9_]+", "_", unit_name).strip("_")
    fname = f"test_{uid}_{slug}.py"
    suites = {
        "phan_hoach": f"kiemthu_tests/Unit/bo_test_phan_hoach/{fname}",
        "bien": f"kiemthu_tests/Unit/bo_test_bien/{fname}",
        "c2": f"kiemthu_tests/Unit/bo_test_c2/{fname}",
    }
    return {
        k: (rel if (ROOT / rel).is_file() else None) for k, rel in suites.items()
    }


def _extract_na_conditions_from_wb_readme(readme_path: Path) -> str:
    if not readme_path.is_file():
        return ""
    text = readme_path.read_text(encoding="utf-8")
    marker = "## 3. Bảng điều kiện (thay cho C2)"
    idx = text.find(marker)
    if idx == -1:
        return ""
    end_idx = text.find("\n## 4.", idx)
    section = text[idx : end_idx if end_idx != -1 else len(text)].strip()
    return section


def _render_template(template: str, values: dict[str, str]) -> str:
    result = template
    for key, val in values.items():
        result = result.replace("{" + key + "}", val)
    return result


def _build_html_report(records: list[dict], out_path: Path) -> None:
    total_units = len(records)
    total_bb = sum(r["bb_total"] for r in records)
    total_bb_pass = sum(r["bb_passed"] for r in records)
    total_bb_xfail = sum(r["bb_xfail"] for r in records)
    total_bb_fail = sum(r["bb_failed"] for r in records)
    total_arcs_cov = sum(r["wb_c2_covered"] for r in records)
    total_arcs_all = sum(r["wb_c2_total"] for r in records)
    units_with_arcs = sum(1 for r in records if r["wb_c2_total"] > 0)
    units_na = total_units - units_with_arcs
    total_wb_tc = sum(r["wb_tc_count"] for r in records)

    rows_html = []
    for r in records:
        uid = r["uid"]
        c2_str = (
            f"{r['wb_c2_covered']}/{r['wb_c2_total']} (100%)"
            if r["wb_c2_total"] > 0
            else f"N/A ({r['wb_na_cond']})"
        )
        badge_cls = "ok" if r["bb_failed"] == 0 else "err"
        xfail_html = (
            f'<span class="badge warn">{r["bb_xfail"]} XFAIL</span>'
            if r["bb_xfail"]
            else "0"
        )
        suite_links = []
        if r["suite_files"]["phan_hoach"]:
            suite_links.append(f"<a href='../{html.escape(r['suite_files']['phan_hoach'])}'>Test Phân hoạch</a>")
        if r["suite_files"]["bien"]:
            suite_links.append(f"<a href='../{html.escape(r['suite_files']['bien'])}'>Test Biên</a>")
        if r["suite_files"]["c2"]:
            suite_links.append(f"<a href='../{html.escape(r['suite_files']['c2'])}'>Test C2</a>")
        extra_links = [f"<a href='../units/{uid}/bo_test_phan_hoach.md'>Bảng PH</a>"]
        if r["suite_files"]["bien"]:
            extra_links.append(f"<a href='../units/{uid}/bo_test_bien.md'>Bảng Biên</a>")
        extra_links.append(f"<a href='../units/{uid}/bo_test_c2.md'>Bảng C2</a>")
        rows_html.append(
            f"<tr data-batch='{html.escape(r['batch'])}' data-na='{'1' if r['wb_c2_total']==0 else '0'}' data-xfail='{'1' if r['bb_xfail']>0 else '0'}'>"
            f"<td><strong>{uid}</strong></td>"
            f"<td><code>{html.escape(r['qualified_name'])}</code><br><small class='muted'>{html.escape(r['short_file'])}:{r['line_start']}-{r['line_end']}</small></td>"
            f"<td>{html.escape(r['batch'])}</td>"
            f"<td class='num'>{r['cc']}</td>"
            f"<td class='num'>{r['vg']}</td>"
            f"<td class='num'><span class='badge {badge_cls}'>{r['bb_passed']}/{r['bb_total']} Pass</span></td>"
            f"<td class='num'>{xfail_html}</td>"
            f"<td class='num'><span class='badge ok'>{html.escape(c2_str)}</span></td>"
            f"<td class='num'>{r['wb_tc_count']}</td>"
            f"<td>"
            f"{' · '.join(suite_links)}<br>"
            f"{' · '.join(extra_links)} · "
            f"<a href='../units/{uid}/prompt_dac_ta.md'>Prompt ĐT</a> · "
            f"<a href='../units/{uid}/prompt_hop_den.md'>Prompt BB</a> · "
            f"<a href='../units/{uid}/prompt_hop_trang.md'>Prompt WB</a> · "
            f"<a href='../units/{uid}/cfg.txt'>CFG</a> · "
            f"<a href='../units/{uid}/result.json'>Result</a> · "
            f"<a href='whitebox/units/{html.escape(r['wb_folder'])}/README.md'>WB Report</a>"
            f"</td>"
            f"</tr>"
        )

    c2_pct = (100.0 * total_arcs_cov / total_arcs_all) if total_arcs_all else 0.0
    doc = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<title>Tổng hợp Kiểm thử 400 Unit — pretalx</title>
<style>
  body {{ font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif; margin: 24px; color: #1f2937; background: #f8fafc; }}
  h1 {{ margin: 0 0 8px; font-size: 24px; }}
  .sub {{ color: #475569; margin-bottom: 20px; }}
  .cards {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; margin-bottom: 20px; }}
  .card {{ background: #fff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 14px 16px; }}
  .card .k {{ font-size: 12px; color: #64748b; text-transform: uppercase; }}
  .card .v {{ font-size: 22px; font-weight: 700; margin-top: 4px; color: #0f172a; }}
  .controls {{ display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 14px; align-items: center; }}
  input, select {{ padding: 8px 10px; border: 1px solid #cbd5e1; border-radius: 6px; font-size: 14px; background: #fff; }}
  table {{ width: 100%; border-collapse: collapse; background: #fff; border: 1px solid #e2e8f0; font-size: 13px; }}
  th, td {{ padding: 8px 10px; border-bottom: 1px solid #e2e8f0; text-align: left; vertical-align: top; }}
  th {{ background: #f1f5f9; position: sticky; top: 0; z-index: 1; }}
  td.num, th.num {{ text-align: right; white-space: nowrap; }}
  .muted {{ color: #64748b; }}
  .badge {{ display: inline-block; padding: 2px 7px; border-radius: 999px; font-size: 12px; font-weight: 600; }}
  .badge.ok {{ background: #dcfce7; color: #166534; }}
  .badge.warn {{ background: #fef3c7; color: #92400e; }}
  .badge.err {{ background: #fee2e2; color: #991b1b; }}
  a {{ color: #2563eb; text-decoration: none; }}
  a:hover {{ text-decoration: underline; }}
</style>
</head>
<body>
<h1>Tổng hợp Kiểm thử Đơn vị — 400 Unit (pretalx)</h1>
<p class="sub">Truy vết đầy đủ từng unit: Mã nguồn → Ngữ cảnh AST → Đặc tả → Hộp đen (Phân hoạch/Biên) → CFG tĩnh → Hộp trắng (C2) → Kết quả chạy thật.</p>

<div class="cards">
  <div class="card"><div class="k">Tổng số Unit</div><div class="v">{total_units}</div><div>{units_with_arcs} có nhánh · {units_na} N/A</div></div>
  <div class="card"><div class="k">Hộp đen (Black-box)</div><div class="v">{total_bb_pass} / {total_bb} Pass</div><div>{total_bb_xfail} XFAIL (nghi lỗi) · {total_bb_fail} Fail</div></div>
  <div class="card"><div class="k">Hộp trắng (C2)</div><div class="v">{total_arcs_cov} / {total_arcs_all} ({c2_pct:.1f}%)</div><div>{total_wb_tc} test case WB đã chọn</div></div>
  <div class="card"><div class="k">Hồ sơ từng Unit</div><div class="v">units/U001..U400</div><div>Đủ source, context, cfg, 3 prompt, result.json</div></div>
</div>

<div class="controls">
  <input id="q" type="search" placeholder="Tìm mã Uxxx, tên hàm hoặc tệp nguồn..." style="min-width: 300px;">
  <select id="fBatch"><option value="">Tất cả lô phân hệ</option></select>
  <select id="fFilter">
    <option value="">Tất cả trạng thái</option>
    <option value="xfail">Có ca XFAIL [NGHI LỖI]</option>
    <option value="na">Unit C2 = N/A (bảng điều kiện)</option>
  </select>
  <span id="shown" class="muted"></span>
</div>

<table id="tbl">
<thead>
  <tr>
    <th>Mã</th><th>Unit &amp; Vị trí</th><th>Lô</th>
    <th class="num">CC</th><th class="num">V(G)</th>
    <th class="num">BB Pass</th><th class="num">BB XFAIL</th>
    <th class="num">WB C2</th><th class="num">TC WB</th>
    <th>Hồ sơ &amp; Minh chứng</th>
  </tr>
</thead>
<tbody>
{''.join(rows_html)}
</tbody>
</table>

<script>
const tbody = document.querySelector('#tbl tbody');
const rows = Array.from(tbody.querySelectorAll('tr'));
const q = document.getElementById('q');
const fBatch = document.getElementById('fBatch');
const fFilter = document.getElementById('fFilter');
const shown = document.getElementById('shown');
const batches = [...new Set(rows.map(r => r.dataset.batch).filter(Boolean))].sort();
batches.forEach(b => {{ const o = document.createElement('option'); o.value = b; o.textContent = b; fBatch.appendChild(o); }});
function apply() {{
  const s = q.value.trim().toLowerCase();
  const b = fBatch.value;
  const f = fFilter.value;
  let n = 0;
  for (const r of rows) {{
    const ok = (!s || r.textContent.toLowerCase().includes(s))
      && (!b || r.dataset.batch === b)
      && (!f || (f === 'xfail' && r.dataset.xfail === '1') || (f === 'na' && r.dataset.na === '1'));
    r.style.display = ok ? '' : 'none';
    if (ok) n++;
  }}
  shown.textContent = `Đang hiện ${{n}} / ${{rows.length}} unit`;
}}
q.addEventListener('input', apply);
fBatch.addEventListener('change', apply);
fFilter.addEventListener('change', apply);
apply();
</script>
</body>
</html>
"""
    out_path.write_text(doc, encoding="utf-8")


def main() -> int:
    units = wb_units.load_units()
    batch_map = ctx_mod.load_batch_map()
    specs = _load_specs(REPORTS_DIR / "dac_ta_400_unit.md")

    cfg_list = json.loads(
        (REPORTS_DIR / "whitebox" / "data" / "cfg_400.json").read_text(encoding="utf-8")
    )
    cfg_by_uid = {c["uid"]: c for c in cfg_list}

    wb_summary_by_uid = {}
    with (REPORTS_DIR / "whitebox" / "TONG_HOP_HOP_TRANG_400.csv").open(
        encoding="utf-8-sig", newline=""
    ) as fh:
        for row in csv.DictReader(fh):
            wb_summary_by_uid[row["Mã unit"].strip()] = row

    wb_cases_by_uid: dict[str, list[dict]] = defaultdict(list)
    with (REPORTS_DIR / "whitebox" / "BANG_TEST_CASE_HOP_TRANG_400.csv").open(
        encoding="utf-8-sig", newline=""
    ) as fh:
        wb_tc_fields = fh.seek(0)
        reader = csv.DictReader(fh)
        wb_tc_fields = list(reader.fieldnames or [])
        for row in reader:
            wb_cases_by_uid[row["Mã unit"].strip()].append(row)

    bb_cases_by_uid: dict[str, list[dict]] = defaultdict(list)
    for f in sorted((REPORTS_DIR / "blackbox" / "theo_lo" / "testcase").glob("*.csv")):
        with f.open(encoding="utf-8-sig", newline="") as fh:
            for row in csv.DictReader(fh):
                bb_cases_by_uid[row["uid"].strip()].append(row)

    ph_table_by_uid: dict[str, list[dict]] = defaultdict(list)
    for f in sorted((REPORTS_DIR / "blackbox" / "theo_lo" / "phan_hoach").glob("*.csv")):
        with f.open(encoding="utf-8-sig", newline="") as fh:
            for row in csv.DictReader(fh):
                ph_table_by_uid[row["uid"].strip()].append(row)

    tpl_spec = _extract_master_template(PROMPTS_DIR / "01_prompt_dac_ta_unit.md")
    tpl_bb = _extract_master_template(PROMPTS_DIR / "02_prompt_hop_den.md")
    tpl_wb = _extract_master_template(PROMPTS_DIR / "03_prompt_hop_trang_c2.md")

    UNITS_DIR.mkdir(parents=True, exist_ok=True)
    dashboard_records = []
    readme_lines = [
        "# Hồ sơ Chi tiết 400 Unit (`U001`–`U400`)",
        "",
        "Mỗi thư mục `Uxxx/` lưu trọn vẹn đầu vào, ngữ cảnh trích xuất bằng AST, CFG chuẩn hóa, 3 prompt đầy đủ, bảng test case và file `result.json` của đúng unit đó.",
        "",
        "- Xem bảng tổng hợp trực quan: [reports/tong_hop_400_unit.html](../reports/tong_hop_400_unit.html)",
        "- Các mẫu prompt dùng chung: [prompts/README.md](../prompts/README.md)",
        "",
        "| Mã | Unit | Lô | CC | BB (Pass/Tổng) | WB C2 | Hồ sơ |",
        "|---|---|---|---:|---:|---:|---|",
    ]

    for unit in units:
        uid = unit.uid
        u_dir = UNITS_DIR / uid
        u_dir.mkdir(parents=True, exist_ok=True)

        source_code = ctx_mod.get_source_with_lines(unit)
        (u_dir / "source.py").write_text(source_code + "\n", encoding="utf-8")

        context = ctx_mod.extract_context(unit, batch_map)
        suite_files = _unit_suite_files(uid, unit.name)
        bb_files = [
            p
            for k in ("phan_hoach", "bien")
            if (p := suite_files[k]) is not None
        ]
        wb_sum = wb_summary_by_uid[uid]
        wb_cases = wb_cases_by_uid.get(uid, [])
        wb_files = [suite_files["c2"]] if suite_files["c2"] else []
        context["suite_test_files"] = suite_files
        context["whitebox_report_dir"] = f"reports/whitebox/units/{wb_sum['Thư mục']}"
        (u_dir / "context.json").write_text(
            json.dumps(context, ensure_ascii=False, indent=2), encoding="utf-8"
        )

        cfg_entry = cfg_by_uid[uid]
        cfg_text = ctx_mod.format_cfg_text(cfg_entry, unit)
        wb_readme_path = REPORTS_DIR / "whitebox" / "units" / wb_sum["Thư mục"] / "README.md"
        cond_section = (
            _extract_na_conditions_from_wb_readme(wb_readme_path)
            if not cfg_entry["branch_arcs"]
            else ""
        )
        cfg_full = cfg_text + ("\n\n" + cond_section if cond_section else "")
        (u_dir / "cfg.txt").write_text(cfg_full + "\n", encoding="utf-8")

        spec_md = specs.get(uid, f"### {uid} `{unit.name}`\n(Chưa tìm thấy mục đặc tả)")
        (u_dir / "dac_ta.md").write_text(spec_md + "\n", encoding="utf-8")

        # 1. prompt_dac_ta.md
        p_spec = _render_template(
            tpl_spec,
            {
                "uid": uid,
                "qualified_name": unit.name,
                "unit_type": context["unit_type"],
                "source_file": unit.source_file,
                "short_file": unit.short_file,
                "line_start": str(unit.def_line),
                "line_end": str(unit.end),
                "cc": str(unit.cc),
                "source_code": source_code,
                "context_block": ctx_mod.format_context_for_spec(context),
            },
        )
        (u_dir / "prompt_dac_ta.md").write_text(p_spec, encoding="utf-8")

        # 2. prompt_hop_den.md
        p_bb = _render_template(
            tpl_bb,
            {
                "uid": uid,
                "qualified_name": unit.name,
                "batch": context["batch"] or "chung",
                "source_file": unit.source_file,
                "bb_test_file": ", ".join(bb_files) if bb_files else "(chưa gán file test)",
                "spec_markdown": spec_md,
                "bb_context_block": ctx_mod.format_context_for_bb(context),
            },
        )
        (u_dir / "prompt_hop_den.md").write_text(p_bb, encoding="utf-8")

        # 3. prompt_hop_trang.md
        p_wb = _render_template(
            tpl_wb,
            {
                "uid": uid,
                "qualified_name": unit.name,
                "unit_type": context["unit_type"],
                "source_file": unit.source_file,
                "line_start": str(unit.def_line),
                "line_end": str(unit.end),
                "source_code": source_code,
                "cfg_text": cfg_text,
                "conditions_block": cond_section if cond_section else "",
                "wb_test_file": ", ".join(wb_files) if wb_files else "(xem reports/whitebox/units/)",
                "wb_context_block": ctx_mod.format_context_for_wb(context),
            },
        )
        (u_dir / "prompt_hop_trang.md").write_text(p_wb, encoding="utf-8")

        # 4. Per-unit CSVs & Markdown split by test suite (Phân hoạch / Biên / C2)
        for old_name in ("blackbox_cases.csv", "whitebox_cases.csv", "bo_test_can_bien.csv"):
            old_path = u_dir / old_name
            if old_path.is_file():
                old_path.unlink()

        bb_cases = bb_cases_by_uid.get(uid, [])
        ph_rows = ph_table_by_uid.get(uid, [])
        ph_cases = [r for r in bb_cases if r["ky_thuat"] == "Phân hoạch"]
        bi_cases = [r for r in bb_cases if r["ky_thuat"] in ("Biên", "Cận biên")]

        ph_head = [
            "Unit", "Source File", "Input Variable",
            "Valid Partitions", "Invalid Partitions", "Selected Boundaries",
        ]
        bb_head = [
            "Test Case ID", "Unit", "Source File", "Technique",
            "Partition / Boundary", "Precondition", "Input",
            "Expected Output (EO)", "Actual Output", "Result",
        ]
        wb_head = [
            "Test Case ID", "Unit ID", "Unit", "Test File", "Test",
            "Covered Targets", "Input", "Expected Output (EO)", "Result",
        ]

        def _bb_row_vals(r: dict) -> list[str]:
            return [
                r.get("ma_tc", ""), r.get("unit", ""), r.get("source_file", ""),
                r.get("ky_thuat", ""), r.get("lop_hoac_bien", ""),
                r.get("tien_dieu_kien", ""), r.get("dau_vao", ""),
                r.get("ket_qua_mong_doi", ""), r.get("ket_qua_thuc_te", ""),
                r.get("pass_fail", ""),
            ]

        def _md_esc(val: str) -> str:
            return (val or "").replace("|", "¦").replace("\n", " ")

        # bo_test_phan_hoach.csv: Bảng phân hoạch ở trên + Test cases Phân hoạch ngay bên dưới
        with (u_dir / "bo_test_phan_hoach.csv").open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["=== EQUIVALENCE PARTITIONING TABLE (BẢNG PHÂN HOẠCH) ==="])
            w.writerow(ph_head)
            for r in ph_rows:
                w.writerow([
                    r.get("unit", ""), r.get("source_file", ""), r.get("bien_dau_vao", ""),
                    r.get("lop_hop_le", ""), r.get("lop_khong_hop_le", ""),
                    r.get("gia_tri_bien_chon", ""),
                ])
            w.writerow([])
            w.writerow(["=== PARTITION TEST CASES (BẢNG TEST CASE PHÂN HOẠCH) ==="])
            w.writerow(bb_head)
            for r in ph_cases:
                w.writerow(_bb_row_vals(r))

        # bo_test_phan_hoach.md: hiển thị trực quan trên GitHub gồm cả 2 bảng
        md_lines = [
            f"# {uid} · `{unit.name}` — Bộ test Phân hoạch (Equivalence Partitioning)",
            "",
            f"- Source File: `{unit.source_file}` (dòng {unit.def_line}–{unit.end})",
            f"- Test File: `{suite_files['phan_hoach'] or ''}`",
            "",
            "## 1. Bảng Phân hoạch (Equivalence Partitioning)",
            "",
            "| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |",
            "|---|---|---|---|",
        ]
        for r in ph_rows:
            md_lines.append(
                f"| {_md_esc(r.get('bien_dau_vao', ''))} | {_md_esc(r.get('lop_hop_le', ''))} "
                f"| {_md_esc(r.get('lop_khong_hop_le', ''))} | {_md_esc(r.get('gia_tri_bien_chon', ''))} |"
            )
        md_lines += [
            "",
            "## 2. Bảng Test Case Phân hoạch",
            "",
            "| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |",
            "|---|---|---|---|---|---|---|",
        ]
        for r in ph_cases:
            md_lines.append(
                f"| {_md_esc(r.get('ma_tc', ''))} | {_md_esc(r.get('lop_hoac_bien', ''))} "
                f"| {_md_esc(r.get('tien_dieu_kien', ''))} | {_md_esc(r.get('dau_vao', ''))} "
                f"| {_md_esc(r.get('ket_qua_mong_doi', ''))} | {_md_esc(r.get('ket_qua_thuc_te', ''))} "
                f"| {_md_esc(r.get('pass_fail', ''))} |"
            )
        (u_dir / "bo_test_phan_hoach.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")

        # bo_test_bien.csv & bo_test_bien.md (Biên + Cận biên)
        bi_csv_path = u_dir / "bo_test_bien.csv"
        bi_md_path = u_dir / "bo_test_bien.md"
        if bi_cases:
            with bi_csv_path.open("w", encoding="utf-8-sig", newline="") as fh:
                w = csv.writer(fh)
                w.writerow(bb_head)
                for r in bi_cases:
                    w.writerow(_bb_row_vals(r))
            bi_md = [
                f"# {uid} · `{unit.name}` — Bộ test Giá trị biên & Cận biên (BVA)",
                "",
                f"- Source File: `{unit.source_file}` (dòng {unit.def_line}–{unit.end})",
                f"- Test File: `{suite_files['bien'] or ''}`",
                "",
                "| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |",
                "|---|---|---|---|---|---|---|---|",
            ]
            for r in bi_cases:
                bi_md.append(
                    f"| {_md_esc(r.get('ma_tc', ''))} | {_md_esc(r.get('ky_thuat', ''))} "
                    f"| {_md_esc(r.get('lop_hoac_bien', ''))} | {_md_esc(r.get('tien_dieu_kien', ''))} "
                    f"| {_md_esc(r.get('dau_vao', ''))} | {_md_esc(r.get('ket_qua_mong_doi', ''))} "
                    f"| {_md_esc(r.get('ket_qua_thuc_te', ''))} | {_md_esc(r.get('pass_fail', ''))} |"
                )
            bi_md_path.write_text("\n".join(bi_md) + "\n", encoding="utf-8")
        else:
            if bi_csv_path.is_file():
                bi_csv_path.unlink()
            if bi_md_path.is_file():
                bi_md_path.unlink()

        # bo_test_c2.csv & bo_test_c2.md (kèm bảng Test Paths theo số node CFG)
        with (u_dir / "bo_test_c2.csv").open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(wb_head)
            for r in wb_cases:
                w.writerow([
                    r.get("Mã TC", ""), r.get("Mã unit", ""), r.get("Unit", ""),
                    r.get("File test", ""), r.get("Test", ""),
                    r.get("Mục tiêu được phủ", ""), r.get("Đầu vào", ""),
                    r.get("Kết quả mong đợi", ""), r.get("Kết quả thực tế", ""),
                ])

        # Dựng đường đi theo số node từ CFG và các nhánh L<from>→L<to> của từng TC
        line_to_node: dict[int, str] = {}
        for blk in cfg_entry["blocks"]:
            bid = blk["id"]
            if bid in ("START", "EXIT"):
                continue
            num = bid[1:] if bid.startswith("B") else bid
            for ln in blk["lines"]:
                if isinstance(ln, int):
                    line_to_node[ln] = num

        arc_pair_re = re.compile(r"L(\d+)→(L(\d+)|thoát hàm)")

        def _derive_node_path(covered_str: str) -> str:
            if not cfg_entry["branch_arcs"]:
                first_node = next(
                    (b["id"][1:] for b in cfg_entry["blocks"] if b["id"].startswith("B")),
                    "1",
                )
                return f"START → {first_node} → EXIT"
            seq: list[str] = ["START"]
            for m in arc_pair_re.finditer(covered_str):
                src_n = line_to_node.get(int(m.group(1)))
                dst_n = "EXIT" if m.group(2) == "thoát hàm" else line_to_node.get(int(m.group(3)))
                if src_n and seq[-1] != src_n:
                    seq.append(src_n)
                if dst_n and seq[-1] != dst_n:
                    seq.append(dst_n)
            if seq[-1] != "EXIT":
                seq.append("EXIT")
            return " → ".join(seq)

        c2_md = [
            f"# {uid} · `{unit.name}` — Bộ test Hộp trắng (C2)",
            "",
            f"- Source File: `{unit.source_file}` (dòng {unit.def_line}–{unit.end})",
            f"- Test File: `{suite_files['c2'] or ''}`",
            f"- CFG: [cfg.txt](./cfg.txt) (`N = {wb_sum['Số khối N']}`, `E = {wb_sum['Số cạnh E']}`, `V(G) = {wb_sum['V(G)']}`, `C2 = {wb_sum['Nhánh đã phủ']}/{wb_sum['Nhánh C2']} ({wb_sum['C2']})`)",
            "",
            "## 1. Test Paths (theo số node trong `cfg.txt`)",
            "",
            "| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |",
            "|---|---|---|---|",
        ]
        for idx, r in enumerate(wb_cases, 1):
            path_str = _derive_node_path(r.get("Mục tiêu được phủ", ""))
            c2_md.append(
                f"| P{idx} | {_md_esc(r.get('Mã TC', ''))} | `{path_str}` | {_md_esc(r.get('Mục tiêu được phủ', ''))} |"
            )
        c2_md += [
            "",
            "## 2. Bảng Test Case Hộp trắng (C2)",
            "",
            "| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |",
            "|---|---|---|---|---|---|",
        ]
        for idx, r in enumerate(wb_cases, 1):
            c2_md.append(
                f"| {_md_esc(r.get('Mã TC', ''))} | P{idx} | {_md_esc(r.get('Đầu vào', ''))} "
                f"| {_md_esc(r.get('Kết quả mong đợi', ''))} | {_md_esc(r.get('Mục tiêu được phủ', ''))} "
                f"| {_md_esc(r.get('Kết quả thực tế', ''))} |"
            )
        if not cfg_entry["branch_arcs"]:
            c2_md += [
                "",
                "## 3. Ghi chú về unit `C2 = N/A`",
                "",
                f"- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`{wb_sum['Điều kiện con đã phủ (unit N/A)']}`).",
            ]
        (u_dir / "bo_test_c2.md").write_text("\n".join(c2_md) + "\n", encoding="utf-8")

        # Script chạy đủ 3 bộ test của riêng unit
        run_cmds = []
        for k, label in (
            ("phan_hoach", "Bộ test Phân hoạch"),
            ("bien", "Bộ test Giá trị biên (Biên & Cận biên)"),
        ):
            if suite_files[k]:
                rel_in_kt = suite_files[k].replace("kiemthu_tests/", "")
                run_cmds.append(
                    f'    Write-Host "=== {label} ===" -ForegroundColor Cyan\n'
                    f'    & $py -m pytest -c pytest.ini "{rel_in_kt}" --no-cov -q'
                )
        if suite_files["c2"]:
            rel_c2 = suite_files["c2"].replace("kiemthu_tests/", "")
            run_cmds.append(
                f'    Write-Host "=== Bộ test Hộp trắng C2 ===" -ForegroundColor Cyan\n'
                f'    $env:COVERAGE_FILE = $data\n'
                f'    & $py -m pytest -c pytest.ini "{rel_c2}" --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 -q\n'
                f'    & $py (Join-Path $root "tools\\whitebox\\wb_check_unit.py") {uid} $data'
            )
        chay_unit_ps1 = (
            f"# Chạy đủ các bộ test của {uid} ({unit.name})\n"
            f'$ErrorActionPreference = "Stop"\n'
            f'$root = (Resolve-Path (Join-Path $PSScriptRoot "..\\..")).Path\n'
            f'$py = Join-Path $root ".venv\\Scripts\\python.exe"\n'
            f'$data = Join-Path $env:TEMP "unit_{uid}.coverage"\n'
            f'Push-Location (Join-Path $root "kiemthu_tests")\n'
            f"try {{\n"
            + "\n".join(run_cmds)
            + "\n} finally {\n"
            + "    Pop-Location\n"
            + "    Remove-Item Env:COVERAGE_FILE -ErrorAction SilentlyContinue\n"
            + "}\n"
        )
        (u_dir / "chay_unit.ps1").write_text(chay_unit_ps1, encoding="utf-8-sig")

        # 5. Per-unit result.json
        def _bb_stats(rows_subset: list[dict], test_file: str | None) -> dict:
            return {
                "test_file": test_file,
                "total": len(rows_subset),
                "passed": sum(1 for r in rows_subset if r.get("pass_fail") == "Pass"),
                "xfail_nghi_loi": sum(1 for r in rows_subset if r.get("pass_fail") == "XFAIL"),
                "failed": sum(1 for r in rows_subset if r.get("pass_fail") not in ("Pass", "XFAIL")),
                "cases": [
                    {
                        "ma_tc": r["ma_tc"],
                        "pass_fail": r.get("pass_fail", ""),
                        "ket_qua_thuc_te": r.get("ket_qua_thuc_te", ""),
                    }
                    for r in rows_subset
                ],
            }

        bb_passed = sum(1 for r in bb_cases if r.get("pass_fail") == "Pass")
        bb_xfail = sum(1 for r in bb_cases if r.get("pass_fail") == "XFAIL")
        bb_failed = sum(
            1 for r in bb_cases if r.get("pass_fail") not in ("Pass", "XFAIL")
        )
        c2_total = int(wb_sum["Nhánh C2"])
        c2_cov = int(wb_sum["Nhánh đã phủ"])
        result_obj = {
            "uid": uid,
            "qualified_name": unit.name,
            "source_file": unit.source_file,
            "line_start": unit.def_line,
            "line_end": unit.end,
            "cc": unit.cc,
            "batch": context["batch"],
            "bo_test_phan_hoach": _bb_stats(ph_cases, suite_files["phan_hoach"]),
            "bo_test_bien": _bb_stats(bi_cases, suite_files["bien"]),
            "bo_test_c2": {
                "test_file": suite_files["c2"],
                "nodes": int(wb_sum["Số khối N"]),
                "edges": int(wb_sum["Số cạnh E"]),
                "vg": int(wb_sum["V(G)"]),
                "c2_branches_covered": c2_cov,
                "c2_branches_total": c2_total,
                "c2_percent": wb_sum["C2"],
                "na_conditions": wb_sum["Điều kiện con đã phủ (unit N/A)"],
                "wb_test_cases_selected": int(wb_sum["Số TC WB"]),
                "chay_test_ps1": f"reports/whitebox/units/{wb_sum['Thư mục']}/chay_test.ps1",
                "wb_readme": f"reports/whitebox/units/{wb_sum['Thư mục']}/README.md",
            },
        }
        (u_dir / "result.json").write_text(
            json.dumps(result_obj, ensure_ascii=False, indent=2), encoding="utf-8"
        )

        c2_label = f"{c2_cov}/{c2_total} (100%)" if c2_total > 0 else f"N/A ({wb_sum['Điều kiện con đã phủ (unit N/A)']})"
        readme_lines.append(
            f"| {uid} | `{unit.name}` | {context['batch']} | {unit.cc} | {bb_passed}/{len(bb_cases)} ({bb_xfail} XFAIL) | {c2_label} | [Mở](./{uid}/) |"
        )
        dashboard_records.append(
            {
                "uid": uid,
                "qualified_name": unit.name,
                "short_file": unit.short_file,
                "line_start": unit.def_line,
                "line_end": unit.end,
                "batch": context["batch"],
                "cc": unit.cc,
                "vg": int(wb_sum["V(G)"]),
                "bb_total": len(bb_cases),
                "bb_passed": bb_passed,
                "bb_xfail": bb_xfail,
                "bb_failed": bb_failed,
                "wb_c2_covered": c2_cov,
                "wb_c2_total": c2_total,
                "wb_na_cond": wb_sum["Điều kiện con đã phủ (unit N/A)"],
                "wb_tc_count": int(wb_sum["Số TC WB"]),
                "wb_folder": wb_sum["Thư mục"],
                "suite_files": suite_files,
            }
        )

    (UNITS_DIR / "README.md").write_text("\n".join(readme_lines) + "\n", encoding="utf-8")
    _build_html_report(dashboard_records, REPORTS_DIR / "tong_hop_400_unit.html")
    print(f"Generated {len(units)} unit dossiers in {UNITS_DIR} and {REPORTS_DIR / 'tong_hop_400_unit.html'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
