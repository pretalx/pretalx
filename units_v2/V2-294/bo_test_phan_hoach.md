# V2-294 · `validate_event_slug_permitted` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/models/event.py` (dòng 57–86)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_294_validate_event_slug_permitted.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``value``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``value``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `value` | P1: chuỗi có `value.lower()` không nằm trong danh sách `forbidden` (ví dụ `"pycon2026"`, `"api-v2"`) → hợp lệ (`None`) | P2: chuỗi chữ thường nằm trong `forbidden` (ví dụ `"orga"`, `"404"`) → `ValidationError` (`code="invalid"`); P3: chuỗi chữ hoa/hỗn hợp có `value.lower()` nằm trong `forbidden` (ví dụ `"ORGA"`, `"Api"`) → `ValidationError` giữ nguyên `value` trong thông báo | độ dài chuỗi quanh slug ngắn nhất bị cấm `"p"` (độ dài 1): `""` (0), `"p"` (1, cấm), `"a"` (1, hợp lệ), `"pp"` (2) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-294-BB-01 | value: P1 | không có | `validate_event_slug_permitted("pycon2026")` | Trả về `None` (không lỗi) | Đúng như kết quả mong đợi | Pass |
| V2-294-BB-02 | value: P2 | không có | `validate_event_slug_permitted("orga")` | Ném `ValidationError` với `code="invalid"`, `params={"value": "orga"}`, thông báo chứa `"orga"` | Đúng như kết quả mong đợi | Pass |
| V2-294-BB-03 | value: P3 | không có | `validate_event_slug_permitted("API")` | Ném `ValidationError` với `code="invalid"`, `params={"value": "API"}`, thông báo chứa `"API"` | Đúng như kết quả mong đợi | Pass |
