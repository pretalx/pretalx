# V2-104 · `check_celery` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/checks.py` (dòng 30–64)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_104_check_celery.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``app_configs``, ``settings.CELERY_TASK_ALWAYS_EAGER``, ``settings.CELERY_RESULT_BACKEND``, `Trạng thái kết nối broker`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `app_configs` | P1: `None` / `[]` (falsy); P2: danh sách không rỗng (truthy) | — | không có biên số/độ dài/vòng lặp |
| `settings.CELERY_TASK_ALWAYS_EAGER` | P1: `True`; P2: `False` | — | không có biên (bool) |
| `settings.CELERY_RESULT_BACKEND` | P1: `""` / `None` (chưa cấu hình); P2: chuỗi URL hợp lệ (đã cấu hình) | — | không có biên |
| Trạng thái kết nối broker | P1: kết nối thành công (`llen` trả về số nguyên); P2: ném `OSError` | — | không có biên |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-104-BB-01 | `app_configs`: P2 (không rỗng) | `CELERY_TASK_ALWAYS_EAGER=False`, `CELERY_RESULT_BACKEND=""` | `check_celery(app_configs=[object()])` | Trả về `[]` (bỏ qua kiểm tra) | Đúng như kết quả mong đợi | Pass |
| V2-104-BB-02 | `app_configs`: P1 (`None`); `ALWAYS_EAGER`: P1 (`True`) | `CELERY_RESULT_BACKEND=""` | `check_celery(app_configs=None)` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
| V2-104-BB-03 | `app_configs`: P1 (`None`); `ALWAYS_EAGER`: P2 (`False`); `RESULT_BACKEND`: P1 (`""`) | — | `check_celery(app_configs=None)` | Trả về 1 `CheckMessage` với `level=ERROR`, `id="pretalx.E001"`, `hint` chứa `#the-celery-section` | Đúng như kết quả mong đợi | Pass |
| V2-104-BB-04 | `app_configs`: P1 (`[]`); `ALWAYS_EAGER`: P2 (`False`); `RESULT_BACKEND`: P2; Broker: P1 (thành công) | `client.llen("celery")` trả về `0` | `check_celery(app_configs=[])` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
| V2-104-BB-05 | `app_configs`: P1 (`None`); `ALWAYS_EAGER`: P2 (`False`); `RESULT_BACKEND`: P2; Broker: P2 (`OSError`) | `broker_connection()` ném `OSError("Connection refused")` | `check_celery(app_configs=None)` | Trả về 1 `CheckMessage` với `level=WARNING`, `id="pretalx.W002"`, `hint="Connection refused"` | Đúng như kết quả mong đợi | Pass |
