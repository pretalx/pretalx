# V2-259 · `JSONSerializer.render` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/export.py` (dòng 184–202)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_259_JSONSerializer_render.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-259-BB-06 | Biên | số dòng dữ liệu = 0 (biên dưới vòng lặp) | `serializer = JSONSerializer()` | `names=["k"]`, `rows=iter([["K"]])`, `file=BytesIO()` | Nội dung ghi chính xác là `"[]"` | Đúng như kết quả mong đợi | Pass |
| V2-259-BB-07 | Cận biên | số dòng dữ liệu = 1 (cận biên dưới) | `serializer = JSONSerializer()` | `names=["k"]`, `rows=iter([["K"], ["v1"]])`, `file=BytesIO()` | JSON parse ra `[{"k": "v1"}]`, không chứa `"},\n"` | Đúng như kết quả mong đợi | Pass |
| V2-259-BB-08 | Cận biên | số dòng dữ liệu = 2 (chuyển trạng thái `empty=False`) | `serializer = JSONSerializer()` | `names=["k"]`, `rows=iter([["K"], ["v1"], ["v2"]])`, `file=BytesIO()` | JSON parse ra `[{"k": "v1"}, {"k": "v2"}]`, chứa `"},\n"` | Đúng như kết quả mong đợi | Pass |
