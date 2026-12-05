# Bộ kiểm thử Hộp đen hợp nhất — V2-143 (`check_admin_email`)

- **File nguồn:** `src/pretalx/common/checks.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_143_check_admin_email.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `settings.ADMINS (số phần tử)` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `app_configs`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `app_configs` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: None hoặc [] (falsy) → kiểm tra cấu hình | P2: danh sách app config khác rỗng → bỏ qua, trả [] | Không có biên số – chỉ phân hoạch |
| `settings.ADMINS (số phần tử)` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: len=0 → cảnh báo I002; P2: len>=1 → [] | - | 0, 1, 2 |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U266-BB-01` | Phân hoạch | app_configs: P2 | settings.ADMINS=[] | app_configs=[<AppConfig common>] | Trả về [] (không kiểm tra ADMINS) | Đúng như kết quả mong đợi | **Pass** |
| `U266-BB-02` | Biên | app_configs: P1; settings.ADMINS (số phần tử): P1 / min (0) | settings.ADMINS=[] | app_configs=None | Trả về list 1 CheckMessage level=INFO, id='pretalx.I002' | Đúng như kết quả mong đợi | **Pass** |
| `U266-BB-03` | Cận biên | app_configs: P1; settings.ADMINS (số phần tử): P2 / min+1 (1) | settings.ADMINS=[('Admin','admin@example.org')] | app_configs=None | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `U266-BB-04` | Cận biên | settings.ADMINS (số phần tử): P2 / min+2 (2) | settings.ADMINS có 2 phần tử | app_configs=[] | Trả về [] (app_configs=[] falsy vẫn kiểm tra) | Đúng như kết quả mong đợi | **Pass** |
