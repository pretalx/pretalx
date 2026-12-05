# U360 · `add_html_below_session_pages` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/receivers.py` (dòng 37–45)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U360_add_html_below_session_pages.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U360-BB-05 | Biên | độ dài: 1 | texts={'agenda_session_below':'a'} | add_html_below_session_pages(sender=event, request=req, submission=s) | Trả về rich_text('a') (vd '<p>a</p>'), khác '' | Đúng như kết quả mong đợi | Pass |
| U360-BB-06 | Cận biên | độ dài: 2 | texts={'agenda_session_below':'ab'} | add_html_below_session_pages(sender=event, request=req, submission=s) | Trả về rich_text('ab') (vd '<p>ab</p>') | Đúng như kết quả mong đợi | Pass |
