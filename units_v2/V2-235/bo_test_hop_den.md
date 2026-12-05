# Bộ kiểm thử Hộp đen hợp nhất — V2-235 (`check_postgres_version_deploy`)

- **File nguồn:** `src/pretalx/common/checks.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_235_check_postgres_version_deploy.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `app_configs` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài danh sách `app_configs`: 0 (`[]`, biên) vs 1 (`[cfg1]`, cận biên).

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `app_configs` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None → gọi _postgres_version_messages(); P2: danh sách rỗng [] → gọi _postgres_version_messages(); P3: danh sách không rỗng [cfg1, ...] → trả về [] | không có | độ dài danh sách `app_configs`: 0 (`[]`, biên) vs 1 (`[cfg1]`, cận biên) |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-235-BB-01` | Phân hoạch | app_configs: P1 (None) | _postgres_version_messages() trả về [Warning('pretalx.W007')] | check_postgres_version_deploy(None) | Trả về [Warning('pretalx.W007')] | Đúng như kết quả mong đợi | **Pass** |
| `V2-235-BB-02` | Phân hoạch | app_configs: P2 ([]) | _postgres_version_messages() trả về [Warning('pretalx.W007')] | check_postgres_version_deploy([]) | Trả về [Warning('pretalx.W007')] | Đúng như kết quả mong đợi | **Pass** |
| `V2-235-BB-03` | Phân hoạch | app_configs: P3 (không rỗng) | _postgres_version_messages() trả về [Warning('pretalx.W007')] | check_postgres_version_deploy(['app1', 'app2']) | Trả về [] và không gọi _postgres_version_messages() | Đúng như kết quả mong đợi | **Pass** |
| `V2-235-BVA-01` | Biên | len(app_configs) = 0 ([]) | _postgres_version_messages() trả về ['W007'] | check_postgres_version_deploy([]) | Trả về ['W007'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-235-BVA-02` | Cận biên | len(app_configs) = 1 ([cfg1]) | _postgres_version_messages() trả về ['W007'] | check_postgres_version_deploy(['cfg1']) | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
