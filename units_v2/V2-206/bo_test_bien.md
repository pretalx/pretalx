# V2-206 · `SpeakerList.get_queryset` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/agenda/views/speaker.py` (dòng 39–54)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_206_SpeakerList_get_queryset.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-206-BB-03 | Biên | `len(q) = 0` (`""`, biên dưới falsy) | `self.request.GET = {"q": ""}` | `SpeakerList.get_queryset(view)` | Không gọi `.filter`, trả về queryset gốc | Đúng như kết quả mong đợi | Pass |
| V2-206-BB-04 | Cận biên | `len(q) = 1` (`"a"`, cận biên min+1 truthy) | `self.request.GET = {"q": "a"}` | `SpeakerList.get_queryset(view)` | Gọi `.filter(effective_name__icontains="a")` và trả về queryset đã lọc | Đúng như kết quả mong đợi | Pass |
