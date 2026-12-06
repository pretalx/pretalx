# V2-112 · `Event.named_plugin_locales` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/models/event.py` (dòng 514–524)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_112_Event_named_plugin_locales.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-112-WB-01 | `START → 1 → 2 → 7 → EXIT` | L518→L524 (thoát vòng lặp) |
| P2 | V2-112-WB-02 | `START → 1 → 2 → 3 → 2 → 7 → EXIT ; START → 1 → 2 → 3 → 4 → 5 → 3 → 2 → 7 → EXIT ; START → 1 → 2 → 3 → 4 → 6 → 3 → 2 → 7 → EXIT` | L518→L519 (lặp); L518→L524 (thoát vòng lặp); L519→L518 (thoát vòng lặp); L519→L520 (lặp); L520→L521 (Đúng); L520→L523 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-112-WB-01 | P1 | `test_c2_outer_loop_zero_iterations` | ev = SimpleNamespace(named_locales=[]) | assert event_model.Event.named_plugin_locales.func(ev) == {} | L518→L524 (thoát vòng lặp) | Pass |
| V2-112-WB-02 | P2 | `test_c2_inner_loop_zero_and_both_isinstance_branches` | ev = SimpleNamespace(named_locales=[('custom', 'Custom Name')]); result = event_model.Event.named_plugin_locales.func(ev) | assert result == {'tlh': 'Klingon', 'custom': 'Custom Name', 'unknown-code': 'unknown-code'} | L518→L519 (lặp); L518→L524 (thoát vòng lặp); L519→L518 (thoát vòng lặp); L519→L520 (lặp); L520→L521 (Đúng); L520→L523 (Sai) | Pass |
