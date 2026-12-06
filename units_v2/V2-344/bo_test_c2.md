# V2-344 · `TeamView.perform_delete` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/organiser.py` (dòng 172–185)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_344_TeamView_perform_delete.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-344-WB-01 | `START → 1 → 2 → 4 → EXIT` | L183→L185 (thoát vòng lặp) |
| P2 | V2-344-WB-02 | `START → 1 → 2 → 3 → 2 → 4 → EXIT` | L183→L184 (lặp); L183→L185 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-344-WB-01 | P1 | `test_c2_loop_L183_zero_iterations` | view, success_calls, warning_calls = _make_view(monkeypatch, []) | assert view.perform_delete() is True; assert success_calls == ['The team was removed.']; assert warning_calls == [] | L183→L185 (thoát vòng lặp) | Pass |
| V2-344-WB-02 | P2 | `test_c2_loop_L183_one_and_two_iterations` | view1, _, warning_calls1 = _make_view(monkeypatch, [('a', 'msg-1')]); view2, _, warning_calls2 = _make_view(monkeypatch, [('a', 'msg-1'), ('b', 'msg-2')]) | assert view1.perform_delete() is True; assert warning_calls1 == ['msg-1']; assert view2.perform_delete() is True (+1 assert) | L183→L184 (lặp); L183→L185 (thoát vòng lặp) | Pass |
