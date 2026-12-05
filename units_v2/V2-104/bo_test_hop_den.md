# Bộ kiểm thử Hộp đen hợp nhất — V2-104 (`check_celery`)

- **File nguồn:** `src/pretalx/common/checks.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_104_check_celery.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `app_configs`, `settings.CELERY_TASK_ALWAYS_EAGER`, `settings.CELERY_RESULT_BACKEND`, `Trạng thái kết nối broker`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `app_configs` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: None / [] (falsy); P2: danh sách không rỗng (truthy) | — | không có biên số/độ dài/vòng lặp |
| `settings.CELERY_TASK_ALWAYS_EAGER` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True; P2: False | — | không có biên (bool) |
| `settings.CELERY_RESULT_BACKEND` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: '' / None (chưa cấu hình); P2: chuỗi URL hợp lệ (đã cấu hình) | — | không có biên |
| `Trạng thái kết nối broker` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: kết nối thành công (llen trả về số nguyên); P2: ném OSError | — | không có biên |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-104-BB-01` | Phân hoạch | app_configs: P2 (không rỗng) | CELERY_TASK_ALWAYS_EAGER=False, CELERY_RESULT_BACKEND='' | check_celery(app_configs=[object()]) | Trả về [] (bỏ qua kiểm tra) | Đúng như kết quả mong đợi | **Pass** |
| `V2-104-BB-02` | Phân hoạch | app_configs: P1 (None); ALWAYS_EAGER: P1 (True) | CELERY_RESULT_BACKEND='' | check_celery(app_configs=None) | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-104-BB-03` | Phân hoạch | app_configs: P1 (None); ALWAYS_EAGER: P2 (False); RESULT_BACKEND: P1 ('') | — | check_celery(app_configs=None) | Trả về 1 CheckMessage với level=ERROR, id='pretalx.E001', hint chứa '#the-celery-section' | Đúng như kết quả mong đợi | **Pass** |
| `V2-104-BB-04` | Phân hoạch | app_configs: P1 ([]); ALWAYS_EAGER: P2 (False); RESULT_BACKEND: P2; Broker: P1 (thành công) | client.llen('celery') trả về 0 | check_celery(app_configs=[]) | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-104-BB-05` | Phân hoạch | app_configs: P1 (None); ALWAYS_EAGER: P2 (False); RESULT_BACKEND: P2; Broker: P2 (OSError) | broker_connection() ném OSError('Connection refused') | check_celery(app_configs=None) | Trả về 1 CheckMessage với level=WARNING, id='pretalx.W002', hint='Connection refused' | Đúng như kết quả mong đợi | **Pass** |
