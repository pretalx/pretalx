# U053 · `EventDashboardView.get_attention_items` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/dashboard.py` (dòng 205–297)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U053_EventDashboardView_get_attention_items.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U053-BB-05 | Biên | outbox: 0 | event public; cfp đóng; có quyền mail; outbox rỗng | get_attention_items(True, {'pending':0,'accepted':0}) | [] | Đúng như kết quả mong đợi | Pass |
| U053-BB-06 | Cận biên | outbox: 1 | event public; cfp đóng; có quyền mail; 1 mail trong outbox | get_attention_items(True, {'pending':0,'accepted':0}) | Mục count 1, text 'email is waiting in the outbox', url event.orga_urls.outbox | Đúng như kết quả mong đợi | Pass |
| U053-BB-07 | Cận biên | reviews_missing: 1 | event public; cfp đóng; reviews_missing=1 | get_attention_items(True, {'pending':0,'accepted':0}) | 1 mục count 1, text số ít 'proposal is waiting for your review', url event.orga_urls.reviews, action 'Review now' | Đúng như kết quả mong đợi | Pass |
| U053-BB-08 | Cận biên | reviews_missing: 2 | event public; cfp đóng; reviews_missing=2 | get_attention_items(True, {'pending':0,'accepted':0}) | count 2, text số nhiều 'proposals are waiting for your review' | Đúng như kết quả mong đợi | Pass |
| U053-BB-09 | Cận biên | pending: 1 | event public; cfp đóng | get_attention_items(True, {'pending':1,'accepted':0}) | Mục count 1, url = orga_urls.submissions + '?state=pending_state__submitted&...' gồm mọi state trừ draft, nối bằng '&'; action 'See changes' | Đúng như kết quả mong đợi | Pass |
| U053-BB-10 | Cận biên | accepted: 1 | event public; cfp đóng | get_attention_items(True, {'pending':0,'accepted':1}) | Mục count 1, text 'session is still unconfirmed', url submissions + '?state=accepted', action 'Show' | Đúng như kết quả mong đợi | Pass |
