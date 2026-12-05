# U101 · `get_line_parts` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/agenda/views/ascii.py` (dòng 111–124)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U101_get_line_parts.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `any(start/end)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `run1 & (start2 or end2)`, `run2 & (start1 or end1)`, `run1 or run2 (không start/end)`, `không gì cả`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `any(start/end)` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số cờ True: 1, 2, 3, 4 | Xét biên mạnh (OFAT) |
| `run1 & (start2 or end2)` | datetime (YYYY-MM-DD HH:MM:SS) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `run2 & (start1 or end1)` | datetime (YYYY-MM-DD HH:MM:SS) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `run1 or run2 (không start/end)` | datetime (YYYY-MM-DD HH:MM:SS) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `không gì cả` | str / độ dài (int) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U101-BB-06 | Biên | any(start/end): P1 (biên số cờ True=1) | - | start1=talk, các khác None | Trả về ['┐'] (get_separator(False,False,True,False)) | Đúng như kết quả mong đợi | Pass |
| U101-BB-07 | Biên | any(start/end): P1 (biên số cờ True=4) | - | end2=start2=start1=end1=talk, run1=run2=None | Trả về ['┼'] (tổng cờ >=3) | Đúng như kết quả mong đợi | Pass |
| U101-BB-08 | Cận biên | any(start/end): P1 (cận biên số cờ True=2) | - | end2=talk, end1=talk, các khác None | Trả về ['┴'] | Đúng như kết quả mong đợi | Pass |
| U101-BB-09 | Cận biên | any(start/end): P1 (cận biên số cờ True=3) | - | end2=start2=start1=talk, end1=None, run1=run2=None | Trả về ['┼'] | Đúng như kết quả mong đợi | Pass |
