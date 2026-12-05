"""Gộp bảng hộp đen theo lô (phân hoạch yếu) thành CSV tổng + Excel.

Đầu vào: theo_lo/phan_hoach/*.csv và theo_lo/testcase/*.csv.
Chạy (cần openpyxl):  python reports/blackbox/merge_blackbox.py
"""

import csv
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SAMPLE = HERE.parent / "unit_branch_sample_400.csv"

PH_COLS = ["unit", "source_file", "bien_dau_vao", "lop_hop_le",
           "lop_khong_hop_le", "gia_tri_bien_chon"]
TC_COLS = ["ma_tc", "unit", "source_file", "ky_thuat", "lop_hoac_bien",
           "tien_dieu_kien", "dau_vao", "ket_qua_mong_doi"]
PH_HEAD = ["Unit", "Source File", "Input Variable", "Valid Partitions",
           "Invalid Partitions", "Selected Boundaries"]
TC_HEAD = ["Test Case ID", "Unit", "Source File", "Technique", "Partition / Boundary",
           "Precondition", "Input", "Expected Output (EO)",
           "Actual Output", "Result"]
CODE = re.compile(r"\b([A-Z]{1,2}\d{1,2})\b")


def read(folder, pattern):
    rows = []
    for f in sorted((HERE / folder).glob(pattern)):
        with f.open(encoding="utf-8-sig", newline="") as fh:
            for r in csv.DictReader(fh):
                rows.append({k: (v or "").strip() for k, v in r.items() if k})
    return rows


def main():
    sample = list(csv.DictReader(SAMPLE.open(encoding="utf-8-sig")))
    units = [{"uid": f"U{i:03d}", **x} for i, x in enumerate(sample, 1)]
    ph = read("theo_lo/phan_hoach", "*.csv")
    tc = read("theo_lo/testcase", "*.csv")
    for r in tc:
        if not r.get("dau_vao"):
            r["dau_vao"] = f"Gọi {r['unit']} với dữ liệu ở cột Tiền điều kiện"
    ph.sort(key=lambda r: r["uid"])
    tc.sort(key=lambda r: (r["uid"], r["ma_tc"]))

    # ---- Kiểm tra ----
    uids = {u["uid"] for u in units}
    by_unit = defaultdict(set)
    for r in tc:
        by_unit[r["uid"]].add(r["ky_thuat"])
    miss_tc = sorted(uids - set(by_unit))
    dup = [k for k, v in Counter(r["ma_tc"] for r in tc).items() if v > 1]
    no_ph = sorted(u for u in by_unit if "Phân hoạch" not in by_unit[u])
    lech = sorted(u for u, s in by_unit.items() if ("Biên" in s) != ("Cận biên" in s))
    # lớp trong bảng phân hoạch chưa được TC nào nhắc tới (kiểm tra gần đúng theo mã lớp)
    codes = defaultdict(set)
    for r in ph:
        codes[r["uid"]] |= set(CODE.findall(r["lop_hop_le"] + " " + r["lop_khong_hop_le"]))
    used = defaultdict(set)
    for r in tc:
        used[r["uid"]] |= set(CODE.findall(r["lop_hoac_bien"]))
    chua_phu = {u: sorted(codes[u] - used[u]) for u in codes if codes[u] - used[u]}

    print(f"Test case: {len(tc)} TC cho {len(by_unit)} unit")
    print("Kỹ thuật:", dict(Counter(r["ky_thuat"] for r in tc)))
    print("Thiếu unit:", miss_tc or "không")
    print("Mã TC trùng:", dup or "không")
    print("Unit không có TC phân hoạch:", no_ph or "không")
    print("Unit lệch biên/cận biên:", lech or "không")
    print(f"Unit còn mã lớp chưa được nhắc tới: {len(chua_phu)}",
          list(chua_phu.items())[:10])

    with (HERE / "BANG_PHAN_HOACH_400.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f); w.writerow(PH_HEAD)
        for r in ph: w.writerow([r[c] for c in PH_COLS])
    with (HERE / "BANG_TEST_CASE_HOP_DEN_400.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f); w.writerow(TC_HEAD)
        for r in tc:
            w.writerow([r[c] for c in TC_COLS] + [r.get("ket_qua_thuc_te", ""), r.get("pass_fail", "")])

    n_tc = Counter(r["uid"] for r in tc)
    n_ph = Counter(r["uid"] for r in ph)
    kt = defaultdict(Counter)
    for r in tc: kt[r["uid"]][r["ky_thuat"]] += 1
    bug = defaultdict(list)
    for r in tc:
        if "NGHI LỖI" in r["ket_qua_mong_doi"]: bug[r["uid"]].append(r["ma_tc"])

    summary_head = [
        "STT", "Unit", "Source File", "Lines", "CC", "Partition Vars",
        "Total TC", "Phân hoạch", "Biên", "Cận biên", "XFAIL / Nghi lỗi",
    ]
    summary_rows = [
        [
            i, u["qualified_name"], u["source_file"],
            f'{u["line_start"]}-{u["line_end"]}', int(u["cyclomatic_complexity"]),
            n_ph[u["uid"]], n_tc[u["uid"]], kt[u["uid"]]["Phân hoạch"],
            kt[u["uid"]]["Biên"], kt[u["uid"]]["Cận biên"], ", ".join(bug[u["uid"]]),
        ]
        for i, u in enumerate(units, 1)
    ]
    ph_rows = [[r[c] for c in PH_COLS] for r in ph]
    tc_rows = [
        [r[c] for c in TC_COLS] + [r.get("ket_qua_thuc_te", ""), r.get("pass_fail", "")]
        for r in tc
    ]
    out = HERE / "BANG_TEST_HOP_DEN_400_UNIT.xlsx"

    try:
        from openpyxl import Workbook
        from openpyxl.styles import Alignment, Font, PatternFill

        wb = Workbook()
        head_font = Font(bold=True, color="FFFFFF")
        head_fill = PatternFill("solid", fgColor="305496")
        wrap = Alignment(wrap_text=True, vertical="top")

        def sheet(ws, header, rows, widths):
            ws.append(header)
            for r in rows: ws.append(r)
            for c in ws[1]:
                c.font, c.fill, c.alignment = head_font, head_fill, wrap
            for row in ws.iter_rows(min_row=2):
                for c in row: c.alignment = wrap
            for i, wd in enumerate(widths):
                ws.column_dimensions[chr(65 + i)].width = wd
            ws.freeze_panes = "A2"
            ws.auto_filter.ref = ws.dimensions

        ws = wb.active; ws.title = "Tong hop"
        sheet(ws, summary_head, summary_rows, [6, 40, 50, 10, 5, 9, 7, 9, 7, 9, 25])
        sheet(wb.create_sheet("Phan hoach - Bien"), PH_HEAD, ph_rows, [35, 40, 30, 45, 45, 45])
        sheet(wb.create_sheet("Test case"), TC_HEAD, tc_rows, [13, 30, 35, 11, 28, 40, 45, 55, 25, 10])
        wb.save(out)
        print("Đã ghi (openpyxl)", out)
        return 1 if (miss_tc or dup) else 0
    except ImportError:
        pass

    try:
        import xlsxwriter

        wb = xlsxwriter.Workbook(str(out))
        hfmt = wb.add_format({"bold": True, "font_color": "#FFFFFF", "bg_color": "#305496", "text_wrap": True, "valign": "top"})
        cfmt = wb.add_format({"text_wrap": True, "valign": "top"})

        def xsheet(name, header, rows, widths):
            ws = wb.add_worksheet(name)
            for c_idx, h in enumerate(header):
                ws.write(0, c_idx, h, hfmt)
            for r_idx, row in enumerate(rows, 1):
                for c_idx, val in enumerate(row):
                    ws.write(r_idx, c_idx, val, cfmt)
            for c_idx, wd in enumerate(widths):
                ws.set_column(c_idx, c_idx, wd)
            ws.freeze_panes(1, 0)
            ws.autofilter(0, 0, len(rows), len(header) - 1)

        xsheet("Tong hop", summary_head, summary_rows, [6, 40, 50, 10, 5, 12, 9, 11, 8, 10, 25])
        xsheet("Phan hoach - Bien", PH_HEAD, ph_rows, [35, 40, 30, 45, 45, 45])
        xsheet("Test case", TC_HEAD, tc_rows, [13, 30, 35, 11, 28, 40, 45, 55, 28, 10])
        wb.close()
        print("Đã ghi (xlsxwriter)", out)
        return 1 if (miss_tc or dup) else 0
    except ImportError:
        print("Không có openpyxl/xlsxwriter: chỉ xuất CSV.")
        return 1 if (miss_tc or dup) else 0


if __name__ == "__main__":
    sys.exit(main())
