# V2-294 · `validate_event_slug_permitted` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/models/event.py` (dòng 57–86)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_294_validate_event_slug_permitted.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``value``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``value`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài chuỗi quanh slug ngắn nhất bị cấm `"p"` (độ dài 1): `""` (0), `"p"` (1, cấm), `"a"` (1, hợp lệ), `"pp"` (2) | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-294-BB-04 | Biên | `len(value) = 0` (`""`) | không có | `validate_event_slug_permitted("")` | Trả về `None` (không nằm trong `forbidden`) | Đúng như kết quả mong đợi | Pass |
| V2-294-BB-05 | Biên | `len(value) = 1` (`"p"`, slug ngắn nhất bị cấm) | không có | `validate_event_slug_permitted("p")` | Ném `ValidationError` (`code="invalid"`, `params={"value": "p"}`) | Đúng như kết quả mong đợi | Pass |
| V2-294-BB-06 | Cận biên | `len(value) = 1` (`"a"`, không bị cấm) | không có | `validate_event_slug_permitted("a")` | Trả về `None` (hợp lệ) | Đúng như kết quả mong đợi | Pass |
| V2-294-BB-07 | Cận biên | `len(value) = 2` (`"pp"`, dài hơn `"p"` 1 ký tự) | không có | `validate_event_slug_permitted("pp")` | Trả về `None` (hợp lệ) | Đúng như kết quả mong đợi | Pass |
