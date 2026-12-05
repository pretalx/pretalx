# V2-203 · `ScheduleMixin.dispatch` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/agenda/views/schedule.py` (dòng 79–91)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_203_ScheduleMixin_dispatch.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-203-BB-04 | Biên | `len(version) = 0` (`""`, biên dưới falsy) | `request.GET = {"version": ""}` | `view.dispatch(request, event="conf")` | Không redirect; trả về kết quả từ `super().dispatch` | Đúng như kết quả mong đợi | Pass |
| V2-203-BB-05 | Cận biên | `len(version) = 1` (`"1"`, cận biên min+1 truthy) | `request.GET = {"version": "1"}`, `reverse` trả về `"/conf/schedule/v/1/"` | `view.dispatch(request, event="conf")` | `HttpResponsePermanentRedirect` (301) tới `"/conf/schedule/v/1/"` | Đúng như kết quả mong đợi | Pass |
