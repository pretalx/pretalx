# V2-175 · `QuestionView.post` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 464–473)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_175_QuestionView_post.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-175-BB-05 | Biên | số `pk` trong `order` = 0 (chuỗi rỗng `""`, min=0) | `self.object.options` có option `pk=1, 2` | `request.POST={"order": ""}` | `HttpResponseBadRequest` (400, `"Missing order parameter"`), không lưu option nào | Đúng như kết quả mong đợi | Pass |
| V2-175-BB-06 | Cận biên | số `pk` trong `order` = 1 (`min+1`) | `self.object.options` có option `pk=1` | `request.POST={"order": "1"}` | `opt1.position=0`, gọi `save(update_fields=["position"])` 1 lần, trả về `self.get(...)` | Đúng như kết quả mong đợi | Pass |
| V2-175-BB-07 | Cận biên | số `pk` trong `order` = 2 (`min+2`) | `self.object.options` có option `pk=1, 2` | `request.POST={"order": "2,1"}` | `opt2.position=0`, `opt1.position=1`, đều gọi `save(update_fields=["position"])`, trả về `self.get(...)` | Đúng như kết quả mong đợi | Pass |
