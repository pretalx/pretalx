# U266 · `check_admin_email` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/checks.py` (dòng 103–115)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U266_check_admin_email.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `settings.ADMINS (số phần tử)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `app_configs`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `settings.ADMINS (số phần tử)` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | 0, 1, 2 | Xét biên mạnh (OFAT) |
| `app_configs` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U266-BB-02 | Biên | app_configs: P1; settings.ADMINS (số phần tử): P1 / min (0) | settings.ADMINS=[] | app_configs=None | Trả về list 1 CheckMessage level=INFO, id='pretalx.I002' | Đúng như kết quả mong đợi | Pass |
| U266-BB-03 | Cận biên | app_configs: P1; settings.ADMINS (số phần tử): P2 / min+1 (1) | settings.ADMINS=[('Admin','admin@example.org')] | app_configs=None | Trả về [] | Đúng như kết quả mong đợi | Pass |
| U266-BB-04 | Cận biên | settings.ADMINS (số phần tử): P2 / min+2 (2) | settings.ADMINS có 2 phần tử | app_configs=[] | Trả về [] (app_configs=[] falsy vẫn kiểm tra) | Đúng như kết quả mong đợi | Pass |
