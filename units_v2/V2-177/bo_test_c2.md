# V2-177 · `DashboardEventListView.get_context_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/dashboard.py` (dòng 78–88)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_177_DashboardEventListView_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-177-WB-01 | `START → 1 → 2 → 6 → EXIT` | L82→L87 (thoát vòng lặp) |
| P2 | V2-177-WB-02 | `START → 1 → 2 → 3 → 4 → 2 → 6 → EXIT` | L82→L83 (lặp); L82→L87 (thoát vòng lặp); L83→L84 (Đúng) |
| P3 | V2-177-WB-03 | `START → 1 → 2 → 3 → 5 → 2 → 6 → EXIT` | L82→L83 (lặp); L82→L87 (thoát vòng lặp); L83→L86 (Sai) |
| P4 | V2-177-WB-04 | `START → 1 → 2 → 3 → 4 → 2 → 6 → EXIT ; START → 1 → 2 → 3 → 5 → 2 → 6 → EXIT` | L82→L83 (lặp); L82→L87 (thoát vòng lặp); L83→L84 (Đúng); L83→L86 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-177-WB-01 | P1 | `test_V2_177_C2_01_empty_queryset_zero_loop` | view, spk = _setup(monkeypatch, []); ctx = view.get_context_data() | assert ctx['current_orga_events'] == []; assert ctx['past_orga_events'] == []; assert ctx['speaker_events'] == ['s1'] (+1 assert) | L82→L87 (thoát vòng lặp) | Pass |
| V2-177-WB-02 | P2 | `test_V2_177_C2_02_current_event_true_branch` | e_cur = SimpleNamespace(date_to=date(2026, 6, 15)); view, _ = _setup(monkeypatch, [e_cur]); ctx = view.get_context_data() | assert ctx['current_orga_events'] == [e_cur]; assert ctx['past_orga_events'] == [] | L82→L83 (lặp); L82→L87 (thoát vòng lặp); L83→L84 (Đúng) | Pass |
| V2-177-WB-03 | P3 | `test_V2_177_C2_03_past_event_false_branch` | e_past = SimpleNamespace(date_to=date(2026, 6, 14)); view, _ = _setup(monkeypatch, [e_past]); ctx = view.get_context_data() | assert ctx['current_orga_events'] == []; assert ctx['past_orga_events'] == [e_past] | L82→L83 (lặp); L82→L87 (thoát vòng lặp); L83→L86 (Sai) | Pass |
| V2-177-WB-04 | P4 | `test_V2_177_C2_04_two_events_both_branches` | e_cur = SimpleNamespace(date_to=date(2026, 6, 20)); e_past = SimpleNamespace(date_to=date(2026, 6, 1)); view, _ = _setup(monkeypatch, [e_cur, e_past]) (+1 thiết lập) | assert ctx['current_orga_events'] == [e_cur]; assert ctx['past_orga_events'] == [e_past] | L82→L83 (lặp); L82→L87 (thoát vòng lặp); L83→L84 (Đúng); L83→L86 (Sai) | Pass |
