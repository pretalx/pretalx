"""Upgrade all 400 unitv2 Black-box prompts, docs (MD/CSV), and pytest docstrings
to the combined Weak Robust ECT + Robust BVA ({B-ε, B, B+ε}, Norm, OFAT) standard.

Actions:
1. Re-renders units_v2/V2-xxx/prompt_hop_den.md for all 400 units from prompts/02_prompt_hop_den.md.
2. Adds a clear "Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)" section to:
   - All 400 units_v2/V2-xxx/bo_test_phan_hoach.md
   - All 177 units_v2/V2-xxx/bo_test_bien.md
   - All 400 kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_*.py (module docstring)
   - All 177 kiemthu_tests/Unit_v2/bo_test_bien/test_*.py (module docstring)
3. Adds "1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh ({B - ε, B, B + ε})"
   above the test case table in all 177 bo_test_bien.md and bo_test_bien.csv files.
4. Produces reports/unitv2/blackbox_robust_audit.json summarizing boundary coverage across 177 units.
"""

from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tools" / "whitebox"))
import build_unitv2_dossiers as b2  # noqa: E402
import extract_unit_context as ctx_mod  # noqa: E402

UNITS_V2_DIR = ROOT / "units_v2"
PROMPTS_DIR = ROOT / "prompts"
REPORTS_V2_DIR = ROOT / "reports" / "unitv2"

SCOPE_MARKER = "## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)"
BVA_TABLE_MARKER = "## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh"


def _render(tpl: str, mapping: dict[str, str]) -> str:
    out = tpl
    for k, v in mapping.items():
        out = out.replace("{" + k + "}", v)
    return out


def _infer_step_and_type(var_name: str, desc: str) -> tuple[str, str]:
    low = (var_name + " " + desc).lower()
    if any(k in low for k in ("float", "decimal", "0.01", "luminance", "ratio", "score", "weight", "tỉ lệ")):
        return "float / Decimal (2 chữ số thập phân)", "ε = 0.01"
    if any(k in low for k in ("datetime", "timestamp", "giờ", "giây", "hour", "minute", "second", "start", "end", "deadline")):
        return "datetime (YYYY-MM-DD HH:MM:SS)", "ε = 1 giây"
    if any(k in low for k in ("date", "ngày", "day")):
        return "date (YYYY-MM-DD)", "ε = 1 ngày"
    if any(k in low for k in ("len(", "độ dài", "chuỗi", "string", "str", "ký tự", "char", "từ", "word", "width", "length")):
        return "str / độ dài (int)", "ε = 1 ký tự"
    if any(k in low for k in ("số ", "count", "list", "set", "dict", "mảng", "phần tử", "locales", "types", "options", "items", "slots", "tags", "tracks", "rooms", "speakers")):
        return "int / số lượng phần tử", "ε = 1"
    if any(k in low for k in ("bool", "true", "false", "flag", "cờ", "bật", "tắt")):
        return "bool", "Không áp dụng (chỉ phân hoạch)"
    return "int / miền có thứ tự", "ε = 1"


def _parse_md_table(text: str, heading_pattern: str) -> list[list[str]]:
    """Extract data rows from the first markdown table after heading_pattern."""
    m = re.search(heading_pattern, text, re.I)
    if not m:
        return []
    sub = text[m.end() :]
    lines = sub.splitlines()
    rows = []
    in_table = False
    for ln in lines:
        s = ln.strip()
        if s.startswith("|") and s.endswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if all(set(c) <= {"-", ":", " "} for c in cells):
                in_table = True
                continue
            if in_table:
                rows.append(cells)
        elif in_table and s:
            break
    return rows


def _extract_input_vars_from_ep(ep_md: str, ctx: dict) -> tuple[list[dict], list[dict]]:
    """Return (boundary_vars, non_boundary_vars) parsed from bo_test_phan_hoach.md."""
    rows = _parse_md_table(ep_md, r"##\s*1\.\s*Bảng Phân hoạch")
    b_vars = []
    nb_vars = []
    for r in rows:
        if len(r) < 4:
            continue
        var_name = r[0]
        valid_p = r[1]
        invalid_p = r[2]
        sel_b = r[3]
        low_b = sel_b.lower()
        has_b = not (
            not sel_b
            or sel_b in ("-", "—", "n/a", "none")
            or "không có biên" in low_b
            or "chỉ phân hoạch" in low_b
        )
        dtype, step = _infer_step_and_type(var_name, valid_p + " " + sel_b)
        entry = {
            "var": var_name,
            "valid": valid_p,
            "invalid": invalid_p,
            "boundaries": sel_b,
            "dtype": dtype,
            "step": step,
        }
        if has_b:
            b_vars.append(entry)
        else:
            nb_vars.append(entry)
    if not b_vars and not nb_vars:
        # Fallback to signature params from context.json
        sig = ctx.get("signature", "")
        m = re.search(r"\((.*)\)", sig)
        if m:
            for p in m.group(1).split(","):
                pname = p.strip().split("=")[0].split(":")[0].strip().lstrip("*")
                if pname and pname not in ("self", "cls"):
                    nb_vars.append(
                        {
                            "var": pname,
                            "valid": "Giá trị hợp lệ theo đặc tả",
                            "invalid": "—",
                            "boundaries": "Không có biên số – chỉ phân hoạch",
                            "dtype": "tham số đầu vào",
                            "step": "—",
                        }
                    )
    return b_vars, nb_vars


def _extract_bva_cases(bien_md: str) -> list[list[str]]:
    """Extract test case rows from bo_test_bien.md."""
    lines = bien_md.splitlines()
    rows = []
    in_tc = False
    for ln in lines:
        s = ln.strip()
        if s.startswith("|") and s.endswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if not in_tc:
                hdr_low = " ".join(c.lower() for c in cells)
                if "test case id" in hdr_low or "mã tc" in hdr_low:
                    in_tc = True
                continue
            if all(set(c) <= {"-", ":", " "} for c in cells):
                continue
            rows.append(cells)
        elif in_tc and rows and s.startswith("#"):
            break
    return rows


def _inject_scope_into_ep_md(ep_path: Path, uid: str, unit_name: str, b_vars: list[dict], nb_vars: list[dict]) -> None:
    text = ep_path.read_text(encoding="utf-8")
    if SCOPE_MARKER in text:
        return
    all_vars = [v["var"] for v in b_vars + nb_vars]
    vars_str = ", ".join(f"`{v}`" for v in all_vars) if all_vars else "các tham số đầu vào trong đặc tả"
    b_str = ", ".join(f"`{v['var']}`" for v in b_vars) if b_vars else "không có biến mang biên số (chỉ phân hoạch)"
    scope_block = (
        f"\n{SCOPE_MARKER}\n\n"
        f"- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): {vars_str}.\n"
        f"- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).\n"
        f"- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).\n"
        f"- **Liên kết với bộ test Biên mạnh**: các biến có biên ({b_str}) được kiểm thử ranh giới `{{B - ε, B, B + ε}}` tại `bo_test_bien.md`.\n"
    )
    idx = text.find("\n## 1.")
    if idx != -1:
        new_text = text[:idx] + "\n" + scope_block + text[idx:]
    else:
        new_text = text + "\n" + scope_block
    ep_path.write_text(new_text, encoding="utf-8")


def _upgrade_bien_md_and_csv(
    bien_md_path: Path,
    bien_csv_path: Path,
    uid: str,
    unit_name: str,
    b_vars: list[dict],
    nb_vars: list[dict],
) -> dict:
    text = bien_md_path.read_text(encoding="utf-8")
    tc_rows = _extract_bva_cases(text)

    # Group boundary descriptions per variable from tc_rows if b_vars is empty
    if not b_vars and tc_rows:
        seen = []
        for r in tc_rows:
            b_desc = r[2] if len(r) > 2 else ""
            v_guess = b_desc.split(":")[0].split("=")[0].strip() or "Biến đầu vào có biên"
            if v_guess not in seen:
                seen.append(v_guess)
                dtype, step = _infer_step_and_type(v_guess, b_desc)
                b_vars.append(
                    {
                        "var": v_guess,
                        "valid": "Theo đặc tả",
                        "invalid": "Ngoài biên",
                        "boundaries": b_desc,
                        "dtype": dtype,
                        "step": step,
                    }
                )

    # Audit: check how many Biên vs Cận biên cases exist
    n_bien = sum(1 for r in tc_rows if len(r) > 1 and "biên" in r[1].lower() and "cận" not in r[1].lower())
    n_can = sum(1 for r in tc_rows if len(r) > 1 and "cận" in r[1].lower())

    if BVA_TABLE_MARKER not in text:
        b_names = ", ".join(f"`{v['var']}`" for v in b_vars) if b_vars else "các biến đầu vào mang biên"
        nb_names = ", ".join(f"`{v['var']}`" for v in nb_vars) if nb_vars else "không có"
        scope_block = (
            f"\n{SCOPE_MARKER}\n\n"
            f"- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): {b_names}.\n"
            f"- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): {nb_names}.\n"
            f"- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.\n\n"
            f"{BVA_TABLE_MARKER}\n\n"
            f"| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{{B - ε, B, B + ε}}`) | Scope Note |\n"
            f"|---|---|---|---|---|\n"
        )
        bva_csv_rows = [
            ["# Bảng 1: Xác định Biến xét biên, Norm, Bước ε & Biên mạnh ({B - ε, B, B + ε})"],
            ["Input Variable", "Type & Step (ε)", "Norm (Baseline)", "Tested Boundary & Adjacent Values ({B - ε, B, B + ε})", "Scope Note"],
        ]
        for v in b_vars:
            norm_hint = "Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)"
            b_vals = v["boundaries"] or "Biên & cận biên theo đặc tả"
            scope_block += f"| `{v['var']}` | {v['dtype']} (`{v['step']}`) | {norm_hint} | {b_vals} | Xét biên mạnh (OFAT) |\n"
            bva_csv_rows.append([v["var"], f"{v['dtype']} ({v['step']})", norm_hint, b_vals, "Xét biên mạnh (OFAT)"])
        for v in nb_vars:
            scope_block += f"| `{v['var']}` | {v['dtype']} | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |\n"
            bva_csv_rows.append([v["var"], v["dtype"], "Norm (mặc định hợp lệ)", "Không có biên số – chỉ phân hoạch", "Giữ cố định ở Norm trong OFAT"])

        # Insert before the existing test case table
        m_tbl = re.search(r"\n\|[^\n]*Test Case ID[^\n]*\|", text, re.I)
        if m_tbl:
            new_text = (
                text[: m_tbl.start()]
                + "\n"
                + scope_block
                + "\n## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)\n"
                + text[m_tbl.start() :]
            )
        else:
            new_text = text + "\n" + scope_block
        bien_md_path.write_text(new_text, encoding="utf-8")

        # Prepend BVA table to bo_test_bien.csv if not already present
        if bien_csv_path.is_file():
            raw_csv = bien_csv_path.read_text(encoding="utf-8-sig")
            if "# Bảng 1:" not in raw_csv:
                with bien_csv_path.open(encoding="utf-8-sig", newline="") as f:
                    orig_rows = list(csv.reader(f))
                with bien_csv_path.open("w", encoding="utf-8-sig", newline="") as f:
                    w = csv.writer(f)
                    w.writerows(bva_csv_rows)
                    w.writerow([])
                    w.writerow(["# Bảng 2: Bảng Test Case Biên & Cận biên (OFAT với Norm)"])
                    w.writerows(orig_rows)

    return {
        "uid": uid,
        "unit_name": unit_name,
        "boundary_vars": [v["var"] for v in b_vars],
        "tc_total": len(tc_rows),
        "n_bien": n_bien,
        "n_can_bien": n_can,
        "has_both_sides_ratio": (n_can >= 2 * max(1, len(b_vars))),
    }


def _add_py_docstring(py_path: Path, uid: str, unit_name: str, suite: str, vars_list: list[str]) -> None:
    if not py_path.is_file():
        return
    src = py_path.read_text(encoding="utf-8")
    if "Biến đầu vào được kiểm thử:" in src:
        return
    v_str = ", ".join(vars_list) if vars_list else "các biến đầu vào theo đặc tả"
    if suite == "phan_hoach":
        method = "Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm)"
    else:
        method = "Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm)"
    doc = (
        f'"""{uid} ({unit_name}) — Bộ test {"Phân hoạch" if suite == "phan_hoach" else "Biên & Cận biên mạnh"}.\n\n'
        f"Biến đầu vào được kiểm thử: {v_str} (không kiểm thử biến cục bộ trong thân hàm).\n"
        f"Phương pháp: {method}.\n"
        f'"""\n\n'
    )
    # Keep `from __future__ import ...` at top if present
    lines = src.splitlines(keepends=True)
    if lines and lines[0].lstrip().startswith(('"""', "'''")):
        # Replace leading comment/docstring cleanly by inserting after existing docstring? No, prepend comment block after future imports
        insert_at = 0
        for i, ln in enumerate(lines):
            if ln.startswith("from __future__"):
                insert_at = i + 1
        # Just add comment header right before first non-future line if already has docstring
        comment = (
            f"# Biến đầu vào được kiểm thử: {v_str}\n"
            f"# Phương pháp: {method}\n"
        )
        new_src = "".join(lines[:insert_at]) + comment + "".join(lines[insert_at:])
    else:
        insert_at = 0
        for i, ln in enumerate(lines):
            if ln.startswith("#") and i == 0:
                continue
            if ln.startswith("from __future__"):
                insert_at = i + 1
        if insert_at > 0:
            new_src = "".join(lines[:insert_at]) + "\n" + doc + "".join(lines[insert_at:])
        else:
            new_src = doc + src
    py_path.write_text(new_src, encoding="utf-8")


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    tpl_bb = b2.old_builder._extract_master_template(PROMPTS_DIR / "02_prompt_hop_den.md")
    v2_items = b2.load_v2_units()

    audit_records = []
    ep_upgraded = 0
    bien_upgraded = 0

    for row, unit in v2_items:
        uid = unit.uid
        u_dir = UNITS_V2_DIR / uid
        ctx = json.loads((u_dir / "context.json").read_text(encoding="utf-8"))
        tf = ctx["v2_test_files"]
        has_bien = (ROOT / tf["bien"]).is_file()

        # 1. Re-render prompt_hop_den.md from the upgraded master prompt
        spec_md = (u_dir / "dac_ta.md").read_text(encoding="utf-8") if (u_dir / "dac_ta.md").is_file() else ""
        p_bb = _render(
            tpl_bb,
            {
                "uid": uid,
                "qualified_name": unit.name,
                "batch": row["stratum"],
                "source_file": unit.source_file,
                "bb_test_file": tf["phan_hoach"] + (f", {tf['bien']}" if has_bien else ""),
                "spec_markdown": spec_md,
                "bb_context_block": b2._v2_driver_context(
                    row, ctx_mod.format_context_for_bb(ctx)
                ),
            },
        )
        (u_dir / "prompt_hop_den.md").write_text(p_bb, encoding="utf-8")

        # 2. Parse input variables & upgrade bo_test_phan_hoach.md + .py docstring
        ep_md_path = u_dir / "bo_test_phan_hoach.md"
        ep_md = ep_md_path.read_text(encoding="utf-8") if ep_md_path.is_file() else ""
        b_vars, nb_vars = _extract_input_vars_from_ep(ep_md, ctx)
        if ep_md_path.is_file():
            _inject_scope_into_ep_md(ep_md_path, uid, unit.name, b_vars, nb_vars)
            ep_upgraded += 1
        _add_py_docstring(
            ROOT / tf["phan_hoach"],
            uid,
            unit.name,
            "phan_hoach",
            [v["var"] for v in b_vars + nb_vars],
        )

        # 3. Upgrade bo_test_bien.md/.csv + .py docstring
        bien_md_path = u_dir / "bo_test_bien.md"
        bien_csv_path = u_dir / "bo_test_bien.csv"
        if has_bien and bien_md_path.is_file():
            rec = _upgrade_bien_md_and_csv(
                bien_md_path, bien_csv_path, uid, unit.name, list(b_vars), list(nb_vars)
            )
            audit_records.append(rec)
            bien_upgraded += 1
            _add_py_docstring(
                ROOT / tf["bien"],
                uid,
                unit.name,
                "bien",
                [v["var"] for v in b_vars] or [v["var"] for v in nb_vars],
            )

    summary = {
        "prompts_rerendered": len(v2_items),
        "ep_docs_upgraded": ep_upgraded,
        "bien_docs_upgraded": bien_upgraded,
        "bien_total_tcs": sum(r["tc_total"] for r in audit_records),
        "bien_units_with_2plus_near_boundary_per_var": sum(1 for r in audit_records if r["has_both_sides_ratio"]),
        "bien_units_needing_lower_or_upper_near_boundary": sum(1 for r in audit_records if not r["has_both_sides_ratio"]),
        "units": audit_records,
    }
    (REPORTS_V2_DIR / "blackbox_robust_audit.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(
        f"Upgraded {len(v2_items)} prompt_hop_den.md, {ep_upgraded} bo_test_phan_hoach, "
        f"{bien_upgraded} bo_test_bien (with BVA variable/Norm/ε table & docstrings).\n"
        f"Audit: {summary['bien_units_with_2plus_near_boundary_per_var']}/{bien_upgraded} boundary units "
        f"already have >=2 near-boundary points/var; "
        f"{summary['bien_units_needing_lower_or_upper_near_boundary']} units have 1-sided near-boundary (e.g. len=0 or 2-point BVA)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
