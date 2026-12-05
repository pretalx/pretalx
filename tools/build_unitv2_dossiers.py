"""Build per-unit dossiers (`units_v2/V2-001..V2-400/`) and migrate overlapping tests.

For all 400 units in ``reports/unitv2/unitv2_400.csv``:
  - Locates each unit via AST and builds its static CFG using ``wb_cfg.build``.
  - Writes ``source.py``, ``context.json`` (AST + driver/stub dependencies),
    ``cfg.txt`` (numbered-node CFG + C2 branch list), ``prompt_dac_ta.md``,
    and ``prompt_hop_trang.md``.

For the 98 units overlapping with the previous 400-unit sample:
  - Migrates ``dac_ta.md``, ``prompt_hop_den.md``, ``bo_test_*.md/.csv``,
    and runnable pytest files into ``kiemthu_tests/Unit_v2/{bo_test_phan_hoach,bo_test_bien,bo_test_c2}/``.
  - Writes ``chay_unit.ps1`` and ``result.json``.

Outputs:
  - ``reports/unitv2/cfg_v2_400.json``
  - ``units_v2/V2-001/`` .. ``units_v2/V2-400/`` + ``units_v2/README.md``
  - ``kiemthu_tests/Unit_v2/``
  - ``reports/unitv2/tong_hop_unitv2_400.html``
"""

from __future__ import annotations

import csv
import html
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tools" / "whitebox"))

import build_unit_dossiers as old_builder  # noqa: E402
import extract_unit_context as ctx_mod  # noqa: E402
import wb_cfg  # noqa: E402
import wb_units  # noqa: E402

V2_CSV = ROOT / "reports" / "unitv2" / "unitv2_400.csv"
V2_UNITS_DIR = ROOT / "units_v2"
V2_TEST_ROOT = ROOT / "kiemthu_tests" / "Unit_v2"
OLD_UNITS_DIR = ROOT / "units"
PROMPTS_DIR = ROOT / "prompts"


def safe_slug(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9_]+", "_", name).strip("_")


def load_v2_units() -> list[tuple[dict, wb_units.Unit]]:
    rows = list(csv.DictReader(V2_CSV.open(encoding="utf-8-sig")))
    result = []
    for row in rows:
        uid = row["unit_id"].strip()
        path = ROOT / row["source_file"].strip()
        _, tree = wb_units.parse_file(path)
        name = row["qualified_name"].strip()
        line_start = int(row["line_start"])
        candidates = [node for qn, node in wb_units._definitions(tree) if qn == name]
        if not candidates:
            raise LookupError(f"{uid} {name} not found in {path}")
        node = min(candidates, key=lambda n: abs(n.lineno - line_start))
        start = min([node.lineno] + [d.lineno for d in node.decorator_list])
        unit = wb_units.Unit(
            uid=uid,
            name=name,
            source_file=row["source_file"].strip(),
            csv_start=line_start,
            csv_end=int(row["line_end"]),
            cc=int(row["V(G)"]),
            node=node,
            start=start,
            def_line=node.lineno,
            end=node.end_lineno,
        )
        result.append((row, unit))
    return result


def _v2_driver_context(row: dict, base_ctx_text: str) -> str:
    extra = [
        f"- Driver gọi trực tiếp: `{row['driver']}`",
        f"- Số lời gọi cần thay bằng stub: `{row['stub_count']}` (Cần stub DB: `{row['needs_db_stub']}`)",
    ]
    deps = (row.get("dependencies") or "").strip()
    if deps:
        extra.append(f"- Danh sách phụ thuộc cần stub/đối tượng giả: {deps}")
    return base_ctx_text + "\n" + "\n".join(extra)


def _render(template: str, values: dict[str, str]) -> str:
    out = template
    for k, v in values.items():
        out = out.replace("{" + k + "}", v)
    return out


def _build_v2_html(records: list[dict], out_path: Path) -> None:
    total = len(records)
    done = sum(1 for r in records if r["migrated"])
    pending = total - done
    total_arcs = sum(r["branch_arcs"] for r in records)

    rows_html = []
    for r in records:
        uid = r["uid"]
        status_badge = (
            '<span class="badge ok">Đã có test (kế thừa ' + html.escape(r["legacy_uid"]) + ")</span>"
            if r["migrated"]
            else '<span class="badge warn">Mới (đã có CFG & Prompt)</span>'
        )
        links = [
            f"<a href='../../units_v2/{uid}/source.py'>Source</a>",
            f"<a href='../../units_v2/{uid}/cfg.txt'>CFG</a>",
            f"<a href='../../units_v2/{uid}/prompt_dac_ta.md'>Prompt ĐT</a>",
            f"<a href='../../units_v2/{uid}/prompt_hop_trang.md'>Prompt C2</a>",
        ]
        if r["migrated"]:
            links.append(f"<a href='../../units_v2/{uid}/dac_ta.md'>Đặc tả</a>")
            links.append(f"<a href='../../units_v2/{uid}/bo_test_phan_hoach.md'>Bảng PH</a>")
            if r["has_bien"]:
                links.append(f"<a href='../../units_v2/{uid}/bo_test_bien.md'>Bảng Biên</a>")
            links.append(f"<a href='../../units_v2/{uid}/bo_test_c2.md'>Bảng C2</a>")
        rows_html.append(
            f"<tr data-status='{'done' if r['migrated'] else 'pending'}' data-stratum='{html.escape(r['stratum'])}'>"
            f"<td><strong>{uid}</strong></td>"
            f"<td><code>{html.escape(r['name'])}</code><br><small class='muted'>{html.escape(r['short_file'])}:{r['line_start']}-{r['line_end']}</small></td>"
            f"<td>{html.escape(r['stratum'])}</td>"
            f"<td class='num'>{r['vg']}</td>"
            f"<td class='num'>{r['branch_arcs']}</td>"
            f"<td class='num'>{r['stub_count']}</td>"
            f"<td>{status_badge}</td>"
            f"<td>{' · '.join(links)}</td>"
            f"</tr>"
        )

    doc = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<title>Tổng hợp Unit v2 (400 Unit) — pretalx</title>
<style>
  body {{ font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif; margin: 24px; color: #1f2937; background: #f8fafc; }}
  h1 {{ margin: 0 0 8px; font-size: 24px; }}
  .sub {{ color: #475569; margin-bottom: 18px; }}
  .cards {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; margin-bottom: 18px; }}
  .card {{ background: #fff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 14px 16px; }}
  .card .k {{ font-size: 12px; color: #64748b; text-transform: uppercase; }}
  .card .v {{ font-size: 22px; font-weight: 700; margin-top: 4px; color: #0f172a; }}
  .controls {{ display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 14px; align-items: center; }}
  input, select {{ padding: 8px 10px; border: 1px solid #cbd5e1; border-radius: 6px; font-size: 14px; background: #fff; }}
  table {{ width: 100%; border-collapse: collapse; background: #fff; border: 1px solid #e2e8f0; font-size: 13px; }}
  th, td {{ padding: 8px 10px; border-bottom: 1px solid #e2e8f0; text-align: left; vertical-align: top; }}
  th {{ background: #f1f5f9; position: sticky; top: 0; }}
  td.num, th.num {{ text-align: right; white-space: nowrap; }}
  .muted {{ color: #64748b; }}
  .badge {{ display: inline-block; padding: 2px 7px; border-radius: 999px; font-size: 12px; font-weight: 600; }}
  .badge.ok {{ background: #dcfce7; color: #166534; }}
  .badge.warn {{ background: #fef3c7; color: #92400e; }}
  a {{ color: #2563eb; text-decoration: none; }}
  a:hover {{ text-decoration: underline; }}
</style>
</head>
<body>
<h1>Tổng hợp Unit v2 — 400 Unit theo Tiêu chí Giáo trình (pretalx)</h1>
<p class="sub">100% unit đều có điểm quyết định trên CFG (V(G) ≥ 2, không có unit N/A). Tổng số nhánh C2: {total_arcs}.</p>
<div class="cards">
  <div class="card"><div class="k">Tổng Unit v2</div><div class="v">{total}</div><div>400/400 đã có source, context, CFG & Prompt</div></div>
  <div class="card"><div class="k">Đã có đủ Test & Đặc tả</div><div class="v">{done} / {total}</div><div>Kế thừa trực tiếp từ bộ 400 unit cũ</div></div>
  <div class="card"><div class="k">Unit mới cần viết Test</div><div class="v">{pending}</div><div>Đã nạp sẵn ngữ cảnh, driver, stub & CFG</div></div>
  <div class="card"><div class="k">Tổng nhánh C2</div><div class="v">{total_arcs}</div><div>0 unit N/A</div></div>
</div>
<div class="controls">
  <input id="q" type="search" placeholder="Tìm V2-xxx, tên hàm hoặc tệp..." style="min-width: 280px;">
  <select id="fStatus"><option value="">Tất cả trạng thái</option><option value="done">Đã có test ({done})</option><option value="pending">Unit mới chưa có test ({pending})</option></select>
  <select id="fStratum"><option value="">Tất cả tầng V(G)</option><option value="V(G) 5+">V(G) 5+</option><option value="V(G) 3-4">V(G) 3-4</option><option value="V(G) 2">V(G) 2</option></select>
  <span id="shown" class="muted"></span>
</div>
<table id="tbl">
<thead><tr><th>Mã</th><th>Unit &amp; Vị trí</th><th>Tầng</th><th class="num">V(G)</th><th class="num">Nhánh C2</th><th class="num">Stubs</th><th>Trạng thái</th><th>Hồ sơ</th></tr></thead>
<tbody>{''.join(rows_html)}</tbody>
</table>
<script>
const rows = Array.from(document.querySelectorAll('#tbl tbody tr'));
const q = document.getElementById('q'), fs = document.getElementById('fStatus'), ft = document.getElementById('fStratum'), shown = document.getElementById('shown');
function apply() {{
  const s = q.value.trim().toLowerCase(), st = fs.value, tr = ft.value; let n = 0;
  for (const r of rows) {{
    const ok = (!s || r.textContent.toLowerCase().includes(s)) && (!st || r.dataset.status === st) && (!tr || r.dataset.stratum === tr);
    r.style.display = ok ? '' : 'none'; if (ok) n++;
  }}
  shown.textContent = `Đang hiện ${{n}} / ${{rows.length}} unit`;
}}
q.addEventListener('input', apply); fs.addEventListener('change', apply); ft.addEventListener('change', apply); apply();
</script>
</body>
</html>"""
    out_path.write_text(doc, encoding="utf-8")


def main() -> int:
    # Map old (source_file, qualified_name) -> old uid (U001..U400)
    old_map = {
        (r["source_file"].strip(), r["qualified_name"].strip()): f"U{i:03d}"
        for i, r in enumerate(
            csv.DictReader(
                (ROOT / "reports" / "unit_branch_sample_400.csv").open(encoding="utf-8-sig")
            ),
            1,
        )
    }

    tpl_spec = old_builder._extract_master_template(PROMPTS_DIR / "01_prompt_dac_ta_unit.md")
    tpl_bb = old_builder._extract_master_template(PROMPTS_DIR / "02_prompt_hop_den.md")
    tpl_wb = old_builder._extract_master_template(PROMPTS_DIR / "03_prompt_hop_trang_c2.md")

    V2_UNITS_DIR.mkdir(parents=True, exist_ok=True)
    for sub in ("bo_test_phan_hoach", "bo_test_bien", "bo_test_c2"):
        d = V2_TEST_ROOT / sub
        d.mkdir(parents=True, exist_ok=True)
        (d / "__init__.py").write_text("", encoding="utf-8")
    (V2_TEST_ROOT / "__init__.py").write_text("", encoding="utf-8")

    v2_items = load_v2_units()
    all_cfgs = []
    records = []
    readme_lines = [
        "# Hồ sơ 400 Unit v2 (`V2-001`–`V2-400`)",
        "",
        "Dựng trực tiếp từ [reports/unitv2/unitv2_400.csv](../reports/unitv2/unitv2_400.csv) (100% có điểm quyết định `V(G) ≥ 2`, `0` unit N/A).",
        "",
        "- Trang tổng hợp trực quan: [reports/unitv2/tong_hop_unitv2_400.html](../reports/unitv2/tong_hop_unitv2_400.html)",
        "",
        "| Mã v2 | Unit | Tầng | V(G) | Nhánh C2 | Trạng thái | Hồ sơ |",
        "|---|---|---|---:|---:|---|---|",
    ]

    migrated_count = 0
    for row, unit in v2_items:
        uid = unit.uid  # V2-001
        uid_file = uid.replace("-", "_")  # V2_001
        slug = safe_slug(unit.name)
        u_dir = V2_UNITS_DIR / uid
        u_dir.mkdir(parents=True, exist_ok=True)

        source_code = ctx_mod.get_source_with_lines(unit)
        (u_dir / "source.py").write_text(source_code + "\n", encoding="utf-8")

        cfg_entry = wb_cfg.build(unit)
        all_cfgs.append(cfg_entry)
        cfg_text = ctx_mod.format_cfg_text(cfg_entry, unit)
        (u_dir / "cfg.txt").write_text(cfg_text + "\n", encoding="utf-8")

        context = ctx_mod.extract_context(unit, {})
        legacy_uid = old_map.get((unit.source_file, unit.name))
        context["legacy_uid"] = legacy_uid
        context["v2_meta"] = {
            "stratum": row["stratum"],
            "vg": int(row["V(G)"]),
            "decision_lines": row["decision_lines"],
            "driver": row["driver"],
            "stub_count": int(row["stub_count"]),
            "needs_db_stub": row["needs_db_stub"],
            "dependencies": row["dependencies"],
        }

        v2_test_files = {
            "phan_hoach": f"kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_{uid_file}_{slug}.py",
            "bien": f"kiemthu_tests/Unit_v2/bo_test_bien/test_{uid_file}_{slug}.py",
            "c2": f"kiemthu_tests/Unit_v2/bo_test_c2/test_{uid_file}_{slug}.py",
        }
        context["v2_test_files"] = v2_test_files

        # Prompt 1: Đặc tả (for all 400)
        p_spec = _render(
            tpl_spec,
            {
                "uid": uid,
                "qualified_name": unit.name,
                "unit_type": context["unit_type"],
                "source_file": unit.source_file,
                "short_file": unit.short_file,
                "line_start": str(unit.def_line),
                "line_end": str(unit.end),
                "cc": str(cfg_entry["vg"]),
                "source_code": source_code,
                "context_block": _v2_driver_context(
                    row, ctx_mod.format_context_for_spec(context)
                ),
            },
        )
        (u_dir / "prompt_dac_ta.md").write_text(p_spec, encoding="utf-8")

        # Prompt 3: Hộp trắng C2 (for all 400 — all have V(G) >= 2!)
        p_wb = _render(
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
                "conditions_block": "",
                "wb_test_file": v2_test_files["c2"],
                "wb_context_block": _v2_driver_context(
                    row, ctx_mod.format_context_for_wb(context)
                ),
            },
        )
        (u_dir / "prompt_hop_trang.md").write_text(p_wb, encoding="utf-8")

        has_bien = False
        if legacy_uid:
            migrated_count += 1
            old_dir = OLD_UNITS_DIR / legacy_uid
            # Migrate spec & docs
            for fname in (
                "dac_ta.md",
                "bo_test_phan_hoach.md",
                "bo_test_phan_hoach.csv",
                "bo_test_bien.md",
                "bo_test_bien.csv",
                "bo_test_c2.md",
                "bo_test_c2.csv",
            ):
                src_f = old_dir / fname
                if src_f.is_file():
                    shutil.copy2(src_f, u_dir / fname)
                    if fname == "bo_test_bien.md":
                        has_bien = True

            spec_md = (u_dir / "dac_ta.md").read_text(encoding="utf-8") if (u_dir / "dac_ta.md").is_file() else ""
            p_bb = _render(
                tpl_bb,
                {
                    "uid": uid,
                    "qualified_name": unit.name,
                    "batch": row["stratum"],
                    "source_file": unit.source_file,
                    "bb_test_file": v2_test_files["phan_hoach"]
                    + (f", {v2_test_files['bien']}" if has_bien else ""),
                    "spec_markdown": spec_md,
                    "bb_context_block": _v2_driver_context(
                        row, ctx_mod.format_context_for_bb(context)
                    ),
                },
            )
            (u_dir / "prompt_hop_den.md").write_text(p_bb, encoding="utf-8")

            # Migrate runnable pytest files into Unit_v2
            old_slug = safe_slug(unit.name)
            for suite_name, dst_rel in v2_test_files.items():
                old_suite_dir = {
                    "phan_hoach": "bo_test_phan_hoach",
                    "bien": "bo_test_bien",
                    "c2": "bo_test_c2",
                }[suite_name]
                old_py = ROOT / "kiemthu_tests" / "Unit" / old_suite_dir / f"test_{legacy_uid}_{old_slug}.py"
                if old_py.is_file():
                    shutil.copy2(old_py, ROOT / dst_rel)

            old_res = json.loads((old_dir / "result.json").read_text(encoding="utf-8"))
            old_res["v2_uid"] = uid
            old_res["legacy_uid"] = legacy_uid
            old_res["v2_test_files"] = {
                k: (v if (ROOT / v).is_file() else None)
                for k, v in v2_test_files.items()
            }
            (u_dir / "result.json").write_text(
                json.dumps(old_res, ensure_ascii=False, indent=2), encoding="utf-8"
            )
            ps_lines = [
                f"# Chạy kiểm thử tái lập cho {uid} ({unit.name})",
                "$ErrorActionPreference = 'Stop'",
                "$root = Resolve-Path (Join-Path $PSScriptRoot '..\\..')",
                "$py = Join-Path $root '.venv\\Scripts\\python.exe'",
                "Push-Location (Join-Path $root 'kiemthu_tests')",
                "try {",
                f"    & $py -m pytest -c pytest.ini Unit_v2/bo_test_phan_hoach/test_{uid_file}_{slug}.py -v --no-cov",
            ]
            if has_bien:
                ps_lines.append(
                    f"    & $py -m pytest -c pytest.ini Unit_v2/bo_test_bien/test_{uid_file}_{slug}.py -v --no-cov"
                )
            ps_lines.extend([
                f"    $env:COVERAGE_FILE = '..\\.wb_cache\\.coverage_{uid_file}'",
                f"    & $py -m pytest -c pytest.ini Unit_v2/bo_test_c2/test_{uid_file}_{slug}.py -v --cov=pretalx --cov-branch --cov-fail-under=0 --cov-report=term",
                f"    & $py ..\\tools\\check_unitv2_c2.py ..\\.wb_cache\\.coverage_{uid_file} --unit {uid}",
                "} finally {",
                "    Pop-Location",
                "}",
            ])
            (u_dir / "chay_unit.ps1").write_text("\n".join(ps_lines) + "\n", encoding="utf-8")
        else:
            # Pending new unit: record clean status JSON
            pending_res = {
                "v2_uid": uid,
                "legacy_uid": None,
                "qualified_name": unit.name,
                "source_file": unit.source_file,
                "line_start": unit.def_line,
                "line_end": unit.end,
                "vg": cfg_entry["vg"],
                "c2_branches_total": len(cfg_entry["branch_arcs"]),
                "status": "pending_generation",
                "ready_artifacts": ["source.py", "context.json", "cfg.txt", "prompt_dac_ta.md", "prompt_hop_trang.md"],
                "missing_artifacts": ["dac_ta.md", "prompt_hop_den.md", "bo_test_phan_hoach", "bo_test_bien", "bo_test_c2"],
            }
            (u_dir / "result.json").write_text(
                json.dumps(pending_res, ensure_ascii=False, indent=2), encoding="utf-8"
            )

        (u_dir / "context.json").write_text(
            json.dumps(context, ensure_ascii=False, indent=2), encoding="utf-8"
        )

        st_label = f"Đã có test ({legacy_uid})" if legacy_uid else "Mới (chờ sinh test)"
        readme_lines.append(
            f"| {uid} | `{unit.name}` | {row['stratum']} | {cfg_entry['vg']} | {len(cfg_entry['branch_arcs'])} | {st_label} | [Mở](./{uid}/) |"
        )
        records.append(
            {
                "uid": uid,
                "name": unit.name,
                "short_file": unit.short_file,
                "line_start": unit.def_line,
                "line_end": unit.end,
                "stratum": row["stratum"],
                "vg": cfg_entry["vg"],
                "branch_arcs": len(cfg_entry["branch_arcs"]),
                "stub_count": int(row["stub_count"]),
                "migrated": bool(legacy_uid),
                "legacy_uid": legacy_uid or "",
                "has_bien": has_bien,
            }
        )

    (ROOT / "reports" / "unitv2" / "cfg_v2_400.json").write_text(
        json.dumps(all_cfgs, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    (V2_UNITS_DIR / "README.md").write_text("\n".join(readme_lines) + "\n", encoding="utf-8")
    _build_v2_html(records, ROOT / "reports" / "unitv2" / "tong_hop_unitv2_400.html")
    print(
        f"Built {len(v2_items)} unitv2 dossiers ({migrated_count} migrated with tests, "
        f"{len(v2_items) - migrated_count} new with source/context/cfg/prompts); "
        f"total C2 arcs={sum(len(c['branch_arcs']) for c in all_cfgs)}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
