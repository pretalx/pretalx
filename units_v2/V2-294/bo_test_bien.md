# V2-294 · `validate_event_slug_permitted` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/models/event.py` (dòng 57–86)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_294_validate_event_slug_permitted.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-294-BB-04 | Biên | `len(value) = 0` (`""`) | không có | `validate_event_slug_permitted("")` | Trả về `None` (không nằm trong `forbidden`) | Đúng như kết quả mong đợi | Pass |
| V2-294-BB-05 | Biên | `len(value) = 1` (`"p"`, slug ngắn nhất bị cấm) | không có | `validate_event_slug_permitted("p")` | Ném `ValidationError` (`code="invalid"`, `params={"value": "p"}`) | Đúng như kết quả mong đợi | Pass |
| V2-294-BB-06 | Cận biên | `len(value) = 1` (`"a"`, không bị cấm) | không có | `validate_event_slug_permitted("a")` | Trả về `None` (hợp lệ) | Đúng như kết quả mong đợi | Pass |
| V2-294-BB-07 | Cận biên | `len(value) = 2` (`"pp"`, dài hơn `"p"` 1 ký tự) | không có | `validate_event_slug_permitted("pp")` | Trả về `None` (hợp lệ) | Đúng như kết quả mong đợi | Pass |
