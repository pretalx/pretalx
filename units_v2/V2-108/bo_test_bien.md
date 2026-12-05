# U158 · `datetimerange` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/templatetags/datetimerange.py` (dòng 49–74)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U158_datetimerange.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `cùng ngày (theo timezone hiện hành)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `start / end có giá trị`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `cùng ngày (theo timezone hiện hành)` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | end = start-ngày 23:59:59 (cùng ngày) / 00:00:00 ngày kế (khác ngày) | Xét biên mạnh (OFAT) |
| `start / end có giá trị` | datetime (YYYY-MM-DD HH:MM:SS) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U158-BB-06 | Biên | cùng ngày (theo timezone hiện hành): end = 23:59:59 cùng ngày (P1) | timezone UTC | start=2025-05-01 10:00, end=2025-05-01 23:59:59 | Dùng định dạng cùng ngày, separator '–' | Đúng như kết quả mong đợi | Pass |
| U158-BB-07 | Cận biên | cùng ngày (theo timezone hiện hành): end = 00:00:00 ngày kế (P2) | timezone UTC | start=2025-05-01 10:00, end=2025-05-02 00:00:00 | Dùng SHORT_DATETIME_FORMAT cho cả hai, separator ' – ' | Đúng như kết quả mong đợi | Pass |
