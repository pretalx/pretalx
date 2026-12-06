# V2-086 · `MailDetail.get_context_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/mails.py` (dòng 350–378)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_086_MailDetail_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-086-WB-01 | `START → 1 → 2 → 3 → 4 → 9 → EXIT` | L352→L353 (Đúng); L354→L355 (Đúng) |
| P2 | V2-086-WB-02 | `START → 1 → 3 → 4 → 9 → EXIT` | L352→L354 (Sai); L354→L355 (Đúng) |
| P3 | V2-086-WB-03 | `START → 1 → 3 → 5 → 6 → 7 → 9 → EXIT` | L352→L354 (Sai); L354→L369 (Sai); L369→L370 (Đúng); L370→L371 (Đúng) |
| P4 | V2-086-WB-04 | `START → 1 → 3 → 5 → 6 → 8 → 9 → EXIT` | L352→L354 (Sai); L354→L369 (Sai); L369→L370 (Đúng); L370→L376 (Sai) |
| P5 | V2-086-WB-05 | `START → 1 → 3 → 5 → 9 → EXIT` | L352→L354 (Sai); L354→L369 (Sai); L369→L378 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-086-WB-01 | P1 | `test_V2_086_C2_history_true_edit_no_error` | view = _make_view(monkeypatch, history_log_entries=[1], permission_action='edit', has_err…; ctx = view.get_context_data() | assert 'tablist' in ctx; assert str(ctx['submit_buttons'][1].label) == 'Save and send' | L352→L353 (Đúng); L354→L355 (Đúng) | Pass |
| V2-086-WB-02 | P2 | `test_V2_086_C2_history_false_edit_has_error` | view = _make_view(monkeypatch, history_log_entries=[], permission_action='edit', has_erro…; ctx = view.get_context_data() | assert 'tablist' not in ctx; assert str(ctx['submit_buttons'][1].label) == 'Save and retry' | L352→L354 (Sai); L354→L355 (Đúng) | Pass |
| V2-086-WB-03 | P3 | `test_V2_086_C2_non_edit_sent_with_template` | view = _make_view(monkeypatch, permission_action='view', state=QueuedMailStates.SENT, tem…; ctx = view.get_context_data() | assert ctx['copy_to_draft_url'] == '/compose/?template=7'; assert ctx['copy_to_draft_method'] == 'get' | L352→L354 (Sai); L354→L369 (Sai); L369→L370 (Đúng); L370→L371 (Đúng) | Pass |
| V2-086-WB-04 | P4 | `test_V2_086_C2_non_edit_sent_without_template` | view = _make_view(monkeypatch, permission_action='view', state=QueuedMailStates.SENT, tem…; ctx = view.get_context_data() | assert ctx['copy_to_draft_url'] == '/copy/'; assert ctx['copy_to_draft_method'] == 'post' | L352→L354 (Sai); L354→L369 (Sai); L369→L370 (Đúng); L370→L376 (Sai) | Pass |
| V2-086-WB-05 | P5 | `test_V2_086_C2_non_edit_draft` | view = _make_view(monkeypatch, permission_action='view', state=QueuedMailStates.DRAFT); ctx = view.get_context_data() | assert 'copy_to_draft_url' not in ctx; assert 'submit_buttons' not in ctx | L352→L354 (Sai); L354→L369 (Sai); L369→L378 (Sai) | Pass |
