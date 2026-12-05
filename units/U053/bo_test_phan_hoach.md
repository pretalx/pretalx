# U053 · `EventDashboardView.get_attention_items` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/dashboard.py` (dòng 205–297)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U053_EventDashboardView_get_attention_items.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| can_change_settings | P1: True; P2: False -> không có mục live, không gọi access_code_blocker | - | không có biên số – chỉ phân hoạch |
| Input [self, can_change_settings, counts] → event.is_public | P1: False -> mục {'type':'live'} (nếu can_change); P2: True | - | không có biên số – chỉ phân hoạch |
| cfp.is_open + access_code_blocker | P1: None -> không cảnh báo; P2: 'track'; P3: giá trị khác ('submission_type') | - | không có biên số – chỉ phân hoạch |
| self.reviews_missing | P1: 0 -> bỏ; P2: >=1 -> mục review | - | 0, 1, 2 (số ít/số nhiều) |
| counts['pending'] | P1: 0; P2: >=1 | - | 0, 1, 2 |
| counts['accepted'] | P1: 0; P2: >=1 | - | 0, 1 |
| quyền mail.list_queuedmail + outbox_count | P1: có quyền, outbox>=1; P2: có quyền, outbox 0; P3: không quyền | - | outbox: 0, 1 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U053-BB-01 | can_change_settings: P1; event.is_public: P1; cfp.is_open + access_code_blocker: P2; self.reviews_missing: P2; counts['pending']: P2; counts['accepted']: P2; quyền mail.list_queuedmail + outbox_count: P1 | event không public, cfp mở, mọi track yêu cầu access code (blocker 'track'); reviews_missing=2; user có mail.list_queuedmail, outbox 1 mail | get_attention_items(True, {'pending':1,'accepted':1}) | 6 mục theo thứ tự: {'type':'live'}, cảnh báo track (url event.cfp.urls.tracks, action 'Tracks', warning True), review (count 2), pending (count 1), accepted (count 1), outbox (count 1) | Đúng như kết quả mong đợi | Pass |
| U053-BB-02 | event.is_public: P2; cfp.is_open + access_code_blocker: P3; self.reviews_missing: P1; counts['pending']: P1; counts['accepted']: P1; quyền mail.list_queuedmail + outbox_count: P2 | event public; cfp mở; không có submission type dùng được không cần code; reviews_missing=0; user có quyền mail, outbox rỗng | get_attention_items(True, {'pending':0,'accepted':0}) | Đúng 1 mục: text 'Your CfP is open, but nobody can submit a proposal without an access code.', url event.cfp.urls.types, action 'Session types', warning True | Đúng như kết quả mong đợi | Pass |
| U053-BB-03 | cfp.is_open + access_code_blocker: P1; quyền mail.list_queuedmail + outbox_count: P3 | event public; cfp mở, có type công khai; reviews_missing=0; user không có quyền mail, outbox 5 mail | get_attention_items(True, {'pending':0,'accepted':0}) | [] ; outbox_mails không được gọi | Đúng như kết quả mong đợi | Pass |
| U053-BB-04 | can_change_settings: P2 | event không public; cfp mở, blocker sẽ là 'track'; mọi đếm 0 | get_attention_items(False, {'pending':0,'accepted':0}) | [] ; access_code_blocker không được gọi | Đúng như kết quả mong đợi | Pass |
