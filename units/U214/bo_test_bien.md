# U214 · `QuestionView.order_handler` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 261–277)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U214_QuestionView_order_handler.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U214-BB-06 | Biên | order: 1 phần tử | orga có quyền | POST ?target=sessions, order='7' | reorder_questions với [(0,7)] | Đúng như kết quả mong đợi | Pass |
| U214-BB-07 | Cận biên | order: 0 phần tử ('') | orga có quyền | POST ?target=speakers, order='' | Không gọi reorder_questions; trả về list (200) | Đúng như kết quả mong đợi | Pass |
| U214-BB-08 | Cận biên | order: dấu phẩy thừa | orga có quyền | POST ?target=sessions, order='1,2,' | HttpResponseBadRequest 400 (phần tử rỗng không phải số) | Đúng như kết quả mong đợi | Pass |
