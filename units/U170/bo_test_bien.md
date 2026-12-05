# U170 · `EventLive.post` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/event.py` (dòng 229–253)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U170_EventLive_post.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U170-BB-05 | Biên | extra: 0 | event chưa public; activate_event trả ([], []) | POST action=activate | 1 messages.success 'This event is now public.'; redirect | Đúng như kết quả mong đợi | Pass |
| U170-BB-06 | Cận biên | extra: 2 | event chưa public; activate_event trả ([], ['m1','m2']) | POST action=activate | 3 messages.success: 'This event is now public.', 'm1', 'm2' | Đúng như kết quả mong đợi | Pass |
