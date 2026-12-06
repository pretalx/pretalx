# V2-178 · `EventDashboardView.get_plugin_tiles` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/dashboard.py` (dòng 299–306)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_178_EventDashboardView_get_plugin_tiles.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-178-WB-01 | `START → 1 → 2 → 3 → 4 → 2 → 6 → EXIT ; START → 1 → 2 → 3 → 5 → 2 → 6 → EXIT` | L301→L302 (lặp); L301→L306 (thoát vòng lặp); L302→L303 (Đúng); L302→L305 (Sai) |
| P2 | V2-178-WB-02 | `START → 1 → 2 → 6 → EXIT` | L301→L306 (thoát vòng lặp) |
| P3 | V2-178-WB-03 | `START → 1 → 2 → 3 → 4 → 2 → 6 → EXIT` | L301→L302 (lặp); L301→L306 (thoát vòng lặp); L302→L303 (Đúng) |
| P4 | V2-178-WB-04 | `START → 1 → 2 → 3 → 5 → 2 → 6 → EXIT` | L301→L302 (lặp); L301→L306 (thoát vòng lặp); L302→L305 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-178-WB-01 | P1 | `test_V2_178_C2_04_two_responses_both_branches` | result, _, _ = _run(monkeypatch, [('r1', ['t1']), ('r2', 't2')]) | assert result == ['t1', 't2'] | L301→L302 (lặp); L301→L306 (thoát vòng lặp); L302→L303 (Đúng); L302→L305 (Sai) | Pass |
| V2-178-WB-02 | P2 | `test_V2_178_C2_01_zero_responses_exit_loop_immediately` | result, stub, ev = _run(monkeypatch, []) | assert result == []; stub.assert_called_once_with(sender=ev) | L301→L306 (thoát vòng lặp) | Pass |
| V2-178-WB-03 | P3 | `test_V2_178_C2_02_list_response_true_branch` | result, _, _ = _run(monkeypatch, [('r1', ['tile1', 'tile2'])]) | assert result == ['tile1', 'tile2'] | L301→L302 (lặp); L301→L306 (thoát vòng lặp); L302→L303 (Đúng) | Pass |
| V2-178-WB-04 | P4 | `test_V2_178_C2_03_non_list_response_false_branch` | result, _, _ = _run(monkeypatch, [('r1', 'tile1')]) | assert result == ['tile1'] | L301→L302 (lặp); L301→L306 (thoát vòng lặp); L302→L305 (Sai) | Pass |
