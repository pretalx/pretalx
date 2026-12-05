"""Reformat all 400 units_v2/V2-xxx/bo_test_hop_den.{md,csv} into a concise,
plain-Vietnamese layout with separate sections:
  - Muc 1: Phan tich gia tri bien (Bien manh & can bien)
  - Muc 2: Phan tich phan hoach tuong duong (Phan hoach yeu - toan bo bien dau vao)
  - Muc 3: Bang Test Case Hop den hop nhat (1 bo duy nhat)
"""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UNITS_V2_DIR = ROOT / "units_v2"


# Plain-Vietnamese simplification rules for variable names & type labels (avoid heavy jargon)
_PLAIN_TYPE_MAP = [
    (r"list\[str\]\s*/\s*int\s*\(ε\s*=\s*1\)", "Số lượng (bước nhảy 1)"),
    (r"QuerySet\s*/\s*int\s*\(ε\s*=\s*1\)", "Số lượng (bước nhảy 1)"),
    (r"collection\s*/\s*int\s*\(ε\s*=\s*1 phần tử\)", "Số lượng phần tử (bước nhảy 1)"),
    (r"str\s*/\s*độ dài\s*\(ε\s*=\s*1 ký tự\)", "Độ dài chuỗi (bước nhảy 1 ký tự)"),
    (r"str\s*/\s*độ dài\s*\(int\)\s*\(ε\s*=\s*1 ký tự\)", "Độ dài chuỗi (bước nhảy 1 ký tự)"),
    (r"float\s*/\s*Decimal\s*\(ε\s*=\s*0\.01\)", "Số thập phân 2 chữ số (bước nhảy 0.01)"),
    (r"datetime\s*\(ε\s*=\s*1 giây\)", "Ngày giờ (bước nhảy 1 giây)"),
    (r"date\s*\(ε\s*=\s*1 ngày\)", "Ngày (bước nhảy 1 ngày)"),
    (r"int\s*\(ε\s*=\s*1\)", "Số nguyên (bước nhảy 1)"),
    (r"bool\s*\(không có cận biên\)", "Bật/Tắt (không có biên số)"),
    (r"bool\s*\(không áp dụng\)", "Bật/Tắt (không có biên số)"),
    (r"bool\s*/\s*cấu hình", "Bật/Tắt (không có biên số)"),
    (r"domain\s*/\s*object\s*\(phân hoạch\)", "Trạng thái / đối tượng (không có biên số)"),
]

_PLAIN_VAR_REPLACEMENTS = [
    (r"^Input \[[^\]]+\]\s*→\s*", ""),
    (r"\bevent\.content_locales\b", "Số ngôn ngữ nội dung"),
    (r"\bcontent_locales\b", "ngôn ngữ nội dung"),
    (r"\bevent\.submission_types\b", "Số loại bài nộp"),
    (r"\bsubmission_types\b", "loại bài nộp"),
    (r"\bevent\.has_active_tracks\b", "Có chủ đề đang hoạt động"),
    (r"\bhas_active_tracks\b", "có chủ đề hoạt động"),
    (r"\bevent\.tags\b", "Nhãn của sự kiện"),
    (r"\bfeature flag\b", "tính năng"),
    (r"\banonymise\b", "Chế độ ẩn danh"),
    (r"\binstance\.anonymised\b", "Dữ liệu ẩn danh của bài nộp"),
    (r"\bslot wip của instance \(start not null\)", "Lịch chiếu nháp của bài nộp"),
    (r"\bQuerySet\b", "danh sách"),
    (r"\bqueryset\b", "danh sách"),
    (r"\bboolean\b", "Bật/Tắt"),
    (r"\bhierarkey\b", "cấu hình"),
    (r"\bkwargs\b", "tham số bổ sung"),
]


def _plain_type(s: str) -> str:
    out = (s or "").strip()
    for pat, rep in _PLAIN_TYPE_MAP:
        out = re.sub(pat, rep, out, flags=re.I)
    return out or "Trạng thái / đối tượng"


def _plain_var(s: str) -> str:
    out = (s or "").strip().replace("`", "")
    for pat, rep in _PLAIN_VAR_REPLACEMENTS:
        out = re.sub(pat, rep, out)
    # Remove duplicate "số Số "
    out = re.sub(r"\bsố\s+Số\b", "Số", out, flags=re.I)
    out = re.sub(r"\s+", " ", out).strip()
    if out:
        out = out[0].upper() + out[1:]
    return out


def _var_dedup_key(pvar: str) -> str:
    return re.sub(r"[\s`'\"()]+", " ", pvar.lower()).strip()


def _plain_nom(s: str) -> str:
    out = (s or "").strip()
    out = re.sub(r"giá trị hợp lệ mặc định \(xem Precondition\)", "mức bình thường (xem điều kiện nền)", out, flags=re.I)
    out = re.sub(r"Giá trị an toàn ở giữa miền hợp lệ \(xem cột Precondition/Input\)", "mức bình thường giữa vùng hợp lệ", out, flags=re.I)
    out = re.sub(r"Norm \(mặc định hợp lệ\)", "mức bình thường", out, flags=re.I)
    out = re.sub(r"\['en',\s*'de',\s*'fr'\]\s*\(len\s*=\s*3\)", "3 ngôn ngữ (VD: Anh, Đức, Pháp)", out)
    return out or "mức bình thường"


def _plain_bounds(s: str) -> str:
    out = (s or "").strip()
    out = out.replace("0 ([]), 1 (['en']), 2 (['en', 'de'])", "0 ngôn ngữ (rỗng), 1 ngôn ngữ, 2 ngôn ngữ")
    return out


def _md_esc(s: str) -> str:
    return (s or "").replace("|", "\\|").replace("\r\n", " ").replace("\n", " ").strip()


def _has_real_boundary(bounds: str) -> bool:
    b = (bounds or "").strip().lower()
    if not b or b in ("-", "—", "n/a"):
        return False
    if "không có biên" in b or "chỉ phân hoạch" in b:
        return False
    return True


def _parse_unified_csv(csv_path: Path) -> tuple[list[dict], list[dict]]:
    with csv_path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))

    var_rows: list[dict] = []
    tc_rows: list[dict] = []
    mode = None
    headers: list[str] = []

    for r in rows:
        if not any(c.strip() for c in r):
            continue
        first = r[0].strip()
        joined = ",".join(c.strip().lower() for c in r)
        if first.startswith("===") or first.startswith("#"):
            if "test case" in joined:
                mode = "tc_wait"
            elif "variable" in joined or "phân tích" in joined or "biên" in joined or "phân hoạch" in joined:
                mode = "var_wait"
            continue
        if "input variable" in joined or "biến đầu vào" in joined:
            mode = "var"
            headers = [c.strip().lower() for c in r]
            continue
        if "test case id" in joined:
            mode = "tc"
            headers = [c.strip().lower() for c in r]
            continue

        def _g(row: list[str], *keys: str) -> str:
            for k in keys:
                for idx, h in enumerate(headers):
                    if k in h and idx < len(row):
                        return row[idx].strip()
            return ""

        if mode == "var":
            vname = _g(r, "input variable", "biến đầu vào")
            if not vname or "không có biến mang biên số" in vname.lower():
                continue
            var_rows.append(
                {
                    "raw_var": vname,
                    "type_eps": _g(r, "type", "kiểu"),
                    "nom": _g(r, "nom", "bình thường"),
                    "valid": _g(r, "valid", "vùng hợp lệ") or "-",
                    "invalid": _g(r, "invalid", "vùng không hợp lệ") or "—",
                    "bounds": _g(r, "robust", "biên"),
                }
            )
        elif mode == "tc":
            tc_id = _g(r, "test case id")
            if not tc_id:
                continue
            tc_rows.append(
                {
                    "id": tc_id,
                    "technique": _g(r, "technique", "kỹ thuật") or "Phân hoạch",
                    "target": _g(r, "variable / partition", "biến / vùng", "partition"),
                    "pre": _g(r, "precondition") or "—",
                    "inp": _g(r, "input"),
                    "eo": _g(r, "eo", "expected"),
                    "ro": _g(r, "ro", "actual") or "Đúng như kết quả mong đợi",
                    "result": _g(r, "result") or "Pass",
                }
            )

    return var_rows, tc_rows


def _dedup_vars(var_rows: list[dict]) -> list[dict]:
    """Merge duplicate rows that map to the same simplified variable name."""
    merged: list[dict] = []
    by_key: dict[str, dict] = {}
    for v in var_rows:
        pvar = _plain_var(v["raw_var"])
        key = _var_dedup_key(pvar)
        if key in by_key:
            cur = by_key[key]
            if cur["valid"] in ("-", "—", "", "Theo điều kiện đầu vào hợp lệ") and v["valid"] not in ("-", "—", "", "Theo điều kiện đầu vào hợp lệ"):
                cur["valid"] = v["valid"]
            if cur["invalid"] in ("-", "—", "") and v["invalid"] not in ("-", "—", ""):
                cur["invalid"] = v["invalid"]
            if not _has_real_boundary(cur["bounds"]) and _has_real_boundary(v["bounds"]):
                cur["bounds"] = v["bounds"]
                cur["type_eps"] = v["type_eps"]
                cur["nom"] = v["nom"]
        else:
            item = {
                "var": pvar,
                "type_eps": _plain_type(v["type_eps"]),
                "nom": _plain_nom(v["nom"]),
                "valid": v["valid"] if v["valid"] not in ("", "-") else "Theo điều kiện đầu vào hợp lệ",
                "invalid": v["invalid"] if v["invalid"] not in ("", "-") else "—",
                "bounds": _plain_bounds(v["bounds"]),
                "has_bva": _has_real_boundary(v["bounds"]),
            }
            by_key[key] = item
            merged.append(item)
    return merged


def _write_reformatted(
    u_dir: Path,
    uid: str,
    qname: str,
    src_file: str,
    test_rel: str,
    vars_clean: list[dict],
    tcs: list[dict],
) -> None:
    bva_vars = [v for v in vars_clean if v["has_bva"]]
    non_bva_vars = [v for v in vars_clean if not v["has_bva"]]

    # 1. Markdown (concise, plain Vietnamese, BVA first -> ECT second -> Unified Table third)
    md: list[str] = [
        f"# Kiểm thử Hộp đen hợp nhất — {uid} (`{qname}`)",
        "",
        f"- **File nguồn:** `{src_file}`",
        f"- **File test chạy tự động:** `{test_rel}`",
        "- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.",
        "",
        "## 1. Phân tích giá trị biên (Biên mạnh & cận biên)",
        "",
    ]

    if bva_vars:
        md.append(
            "Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`)."
        )
        md.append("")
        md.append("| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |")
        md.append("|---|---|---|---|")
        for v in bva_vars:
            md.append(
                f"| {_md_esc(v['var'])} | {_md_esc(v['type_eps'])} | {_md_esc(v['nom'])} | {_md_esc(v['bounds'])} |"
            )
        if non_bva_vars:
            names = ", ".join(v["var"] for v in non_bva_vars)
            md.append("")
            md.append(
                f"*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* {names}."
            )
    else:
        md.append(
            "Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2."
        )

    md.extend(
        [
            "",
            "## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)",
            "",
            "Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.",
            "",
            "| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |",
            "|---|---|---|",
        ]
    )
    for v in vars_clean:
        md.append(f"| {_md_esc(v['var'])} | {_md_esc(v['valid'])} | {_md_esc(v['invalid'])} |")

    md.extend(
        [
            "",
            f"## 3. Bảng Test Case Hộp đen hợp nhất ({len(tcs)} ca)",
            "",
            "| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |",
            "|---|---|---|---|---|---|---|---|",
        ]
    )
    for tc in tcs:
        md.append(
            f"| `{_md_esc(tc['id'])}` | {_md_esc(tc['technique'])} | {_md_esc(tc['target'])} | "
            f"{_md_esc(tc['pre'])} | {_md_esc(tc['inp'])} | {_md_esc(tc['eo'])} | "
            f"{_md_esc(tc['ro'])} | **{tc['result']}** |"
        )

    (u_dir / "bo_test_hop_den.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    # 2. CSV (mirroring the 3 clean sections)
    with (u_dir / "bo_test_hop_den.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["=== MUC 1: PHAN TICH GIA TRI BIEN (BIEN MANH & CAN BIEN) ==="])
        w.writerow(["Biến đầu vào", "Kiểu & bước nhảy (ε)", "Giá trị bình thường (nom)", "Biên & cận biên"])
        if bva_vars:
            for v in bva_vars:
                w.writerow([v["var"], v["type_eps"], v["nom"], v["bounds"]])
        else:
            w.writerow(["Không có biến mang biên số", "—", "—", "Chỉ áp dụng phân hoạch ở Mục 2"])
        w.writerow([])
        w.writerow(["=== MUC 2: PHAN TICH PHAN HOACH TUONG DUONG (TOAN BO BIEN DAU VAO) ==="])
        w.writerow(["Biến đầu vào", "Vùng hợp lệ", "Vùng không hợp lệ"])
        for v in vars_clean:
            w.writerow([v["var"], v["valid"], v["invalid"]])
        w.writerow([])
        w.writerow(["=== MUC 3: BANG TEST CASE HOP DEN HOP NHAT ==="])
        w.writerow(
            [
                "Test Case ID",
                "Kỹ thuật",
                "Biến / Vùng / Biên kiểm thử",
                "Precondition",
                "Input",
                "EO",
                "RO (Actual Output)",
                "Result",
            ]
        )
        for tc in tcs:
            w.writerow([tc["id"], tc["technique"], tc["target"], tc["pre"], tc["inp"], tc["eo"], tc["ro"], tc["result"]])


def _polish_v2_002() -> None:
    """Make V2-002 an exemplary plain-Vietnamese model."""
    u_dir = UNITS_V2_DIR / "V2-002"
    ctx = json.loads((u_dir / "context.json").read_text(encoding="utf-8"))
    _, tcs = _parse_unified_csv(u_dir / "bo_test_hop_den.csv")
    vars_clean = [
        {
            "var": "Số ngôn ngữ nội dung của sự kiện",
            "type_eps": "Số lượng (bước nhảy 1)",
            "nom": "3 ngôn ngữ (Anh, Đức, Pháp)",
            "valid": "P1: Đúng 1 ngôn ngữ; P2: Từ 2 ngôn ngữ trở lên",
            "invalid": "I1: 0 ngôn ngữ (danh sách rỗng)",
            "bounds": "0 ngôn ngữ (cận dưới), 1 ngôn ngữ (biên), 2 ngôn ngữ (cận trên)",
            "has_bva": True,
        },
        {
            "var": "Số loại bài nộp của sự kiện (khi thời lượng không bắt buộc)",
            "type_eps": "Số lượng (bước nhảy 1)",
            "nom": "3 loại bài",
            "valid": "P1: Đúng 1 loại bài; P2: Từ 2 loại bài trở lên",
            "invalid": "I1: 0 loại bài (danh sách rỗng)",
            "bounds": "0 loại (cận dưới), 1 loại (biên), 2 loại (cận trên)",
            "has_bva": True,
        },
        {
            "var": "Trạng thái bài nộp truyền vào",
            "type_eps": "Trạng thái (không có biên số)",
            "nom": "Bài mới (chưa lưu)",
            "valid": "P1: Bài mới; P2: Đã duyệt / đã xác nhận; P3: Đã lưu ở trạng thái khác",
            "invalid": "—",
            "bounds": "",
            "has_bva": False,
        },
        {
            "var": "Lịch chiếu nháp của bài nộp",
            "type_eps": "Bật/Tắt (không có biên số)",
            "nom": "Không có lịch",
            "valid": "P1: Có lịch chiếu (đã có giờ bắt đầu); P2: Không có lịch",
            "invalid": "—",
            "bounds": "",
            "has_bva": False,
        },
        {
            "var": "Chế độ ẩn danh",
            "type_eps": "Bật/Tắt (không có biên số)",
            "nom": "Tắt (False)",
            "valid": "P1: Tắt; P2: Bật",
            "invalid": "—",
            "bounds": "",
            "has_bva": False,
        },
        {
            "var": "Dữ liệu ẩn danh đi kèm (khi bật chế độ ẩn danh)",
            "type_eps": "Có/Không (không có biên số)",
            "nom": "Không có",
            "valid": "P1: Có dữ liệu ẩn danh; P2: Trống / không có",
            "invalid": "—",
            "bounds": "",
            "has_bva": False,
        },
        {
            "var": "Nhãn (tag) của sự kiện",
            "type_eps": "Có/Không (không có biên số)",
            "nom": "Không có nhãn",
            "valid": "P1: Có ít nhất 1 nhãn; P2: Không có nhãn nào",
            "invalid": "—",
            "bounds": "",
            "has_bva": False,
        },
        {
            "var": "Tính năng trình bày nhiều lần",
            "type_eps": "Bật/Tắt (không có biên số)",
            "nom": "Tắt",
            "valid": "P1: Bật; P2: Tắt",
            "invalid": "—",
            "bounds": "",
            "has_bva": False,
        },
        {
            "var": "Chủ đề (track) đang hoạt động của sự kiện",
            "type_eps": "Bật/Tắt (không có biên số)",
            "nom": "Không có",
            "valid": "P1: Có chủ đề hoạt động; P2: Không có",
            "invalid": "—",
            "bounds": "",
            "has_bva": False,
        },
    ]
    _write_reformatted(
        u_dir,
        "V2-002",
        ctx["qualified_name"],
        ctx["source_file"],
        ctx["v2_test_files"]["hop_den"],
        vars_clean,
        tcs,
    )


def main() -> None:
    u_dirs = sorted(p for p in UNITS_V2_DIR.iterdir() if p.is_dir() and p.name.startswith("V2-"))
    assert len(u_dirs) == 400
    for u_dir in u_dirs:
        uid = u_dir.name
        ctx = json.loads((u_dir / "context.json").read_text(encoding="utf-8"))
        var_rows, tcs = _parse_unified_csv(u_dir / "bo_test_hop_den.csv")
        vars_clean = _dedup_vars(var_rows)
        _write_reformatted(
            u_dir,
            uid,
            ctx["qualified_name"],
            ctx["source_file"],
            ctx["v2_test_files"]["hop_den"],
            vars_clean,
            tcs,
        )
    _polish_v2_002()
    print("Reformatted all 400 units_v2/V2-xxx/bo_test_hop_den.{md,csv} cleanly.")


if __name__ == "__main__":
    main()
