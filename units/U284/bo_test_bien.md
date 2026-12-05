# U284 · `render_to_mail` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/domain/render.py` (dòng 61–102)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U284_render_to_mail.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U284-BB-04 | Biên | len subject 200 | - | subject_template='a'*200 | subject=='a'*200 (không cắt) | Đúng như kết quả mong đợi | Pass |
| U284-BB-05 | Cận biên | len subject 199 | - | subject_template='a'*199 | subject=='a'*199 | Đúng như kết quả mong đợi | Pass |
| U284-BB-06 | Cận biên | len subject 201 | - | subject_template='a'*201 | subject=='a'*198+'…' (len 199) | Đúng như kết quả mong đợi | Pass |
