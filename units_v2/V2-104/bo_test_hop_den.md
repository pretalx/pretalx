# Kiểm thử Hộp đen hợp nhất — V2-104 (`check_celery`)

- **File nguồn:** `src/pretalx/common/checks.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_104_check_celery.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| App_configs | P1: None / [] (falsy); P2: danh sách không rỗng (truthy) | — |
| Settings.CELERY_TASK_ALWAYS_EAGER | P1: True; P2: False | — |
| Settings.CELERY_RESULT_BACKEND | P1: '' / None (chưa cấu hình); P2: chuỗi URL hợp lệ (đã cấu hình) | — |
| Trạng thái kết nối broker | P1: kết nối thành công (llen trả về số nguyên); P2: ném OSError | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-104-BB-01` | Phân hoạch | app_configs: P2 (không rỗng) | CELERY_TASK_ALWAYS_EAGER=False, CELERY_RESULT_BACKEND='' | check_celery(app_configs=[object()]) | Trả về [] (bỏ qua kiểm tra) | Đúng như kết quả mong đợi | **Pass** |
| `V2-104-BB-02` | Phân hoạch | app_configs: P1 (None); ALWAYS_EAGER: P1 (True) | CELERY_RESULT_BACKEND='' | check_celery(app_configs=None) | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-104-BB-03` | Phân hoạch | app_configs: P1 (None); ALWAYS_EAGER: P2 (False); RESULT_BACKEND: P1 ('') | — | check_celery(app_configs=None) | Trả về 1 CheckMessage với level=ERROR, id='pretalx.E001', hint chứa '#the-celery-section' | Đúng như kết quả mong đợi | **Pass** |
| `V2-104-BB-04` | Phân hoạch | app_configs: P1 ([]); ALWAYS_EAGER: P2 (False); RESULT_BACKEND: P2; Broker: P1 (thành công) | client.llen('celery') trả về 0 | check_celery(app_configs=[]) | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-104-BB-05` | Phân hoạch | app_configs: P1 (None); ALWAYS_EAGER: P2 (False); RESULT_BACKEND: P2; Broker: P2 (OSError) | broker_connection() ném OSError('Connection refused') | check_celery(app_configs=None) | Trả về 1 CheckMessage với level=WARNING, id='pretalx.W002', hint='Connection refused' | Đúng như kết quả mong đợi | **Pass** |
