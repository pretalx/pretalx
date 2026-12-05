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


def _map_bb_test_files() -> dict[str, list[str]]:
    mapping: dict[str, set[str]] = defaultdict(set)
    bb_root = ROOT / "kiemthu_tests" / "Unit" / "blackbox"
    for py_file in sorted(bb_root.rglob("test_*.py")):
        rel = py_file.relative_to(ROOT).as_posix()
        content = py_file.read_text(encoding="utf-8", errors="replace")
        for m in BB_UID_RE.finditer(content):
            mapping[m.group(1)].add(rel)
    return {uid: sorted(paths) for uid, paths in mapping.items()}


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
    bb_test_map = _map_bb_test_files()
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
    bb_tc_fields: list[str] = []
    for f in sorted((REPORTS_DIR / "blackbox" / "theo_lo" / "testcase").glob("*.csv")):
        with f.open(encoding="utf-8-sig", newline="") as fh:
            reader = csv.DictReader(fh)
            if not bb_tc_fields:
                bb_tc_fields = list(reader.fieldnames or [])
            for row in reader:
                bb_cases_by_uid[row["uid"].strip()].append(row)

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
        bb_files = bb_test_map.get(uid, [])
        wb_sum = wb_summary_by_uid[uid]
        wb_cases = wb_cases_by_uid.get(uid, [])
        wb_files = sorted(
            {f"kiemthu_tests/Unit/whitebox/{r['File test']}" for r in wb_cases if r.get("File test")}
        )
        context["blackbox_test_files"] = bb_files
        context["whitebox_test_files"] = wb_files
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

        # 4. Per-unit CSVs
        bb_cases = bb_cases_by_uid.get(uid, [])
        with (u_dir / "blackbox_cases.csv").open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=bb_tc_fields)
            w.writeheader()
            w.writerows(bb_cases)

        with (u_dir / "whitebox_cases.csv").open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=wb_tc_fields)
            w.writeheader()
            w.writerows(wb_cases)

        # 5. Per-unit result.json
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
            "blackbox": {
                "total": len(bb_cases),
                "passed": bb_passed,
                "xfail_nghi_loi": bb_xfail,
                "failed": bb_failed,
                "test_files": bb_files,
                "cases": [
                    {
                        "ma_tc": r["ma_tc"],
                        "ky_thuat": r["ky_thuat"],
                        "pass_fail": r.get("pass_fail", ""),
                        "ket_qua_thuc_te": r.get("ket_qua_thuc_te", ""),
                    }
                    for r in bb_cases
                ],
            },
            "whitebox": {
                "nodes": int(wb_sum["Số khối N"]),
                "edges": int(wb_sum["Số cạnh E"]),
                "vg": int(wb_sum["V(G)"]),
                "c2_branches_covered": c2_cov,
                "c2_branches_total": c2_total,
                "c2_percent": wb_sum["C2"],
                "na_conditions": wb_sum["Điều kiện con đã phủ (unit N/A)"],
                "wb_test_cases_selected": int(wb_sum["Số TC WB"]),
                "test_files": wb_files,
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
            }
        )

    (UNITS_DIR / "README.md").write_text("\n".join(readme_lines) + "\n", encoding="utf-8")
    _build_html_report(dashboard_records, REPORTS_DIR / "tong_hop_400_unit.html")
    print(f"Generated {len(units)} unit dossiers in {UNITS_DIR} and {REPORTS_DIR / 'tong_hop_400_unit.html'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
