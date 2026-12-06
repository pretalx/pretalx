# V2-258 · `ActionsColumn.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 270–278)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_258_ActionsColumn___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-258-WB-01 | `START → 1 → 2 → EXIT` | L276→thoát hàm (thoát vòng lặp) |
| P2 | V2-258-WB-02 | `START → 1 → 2 → 3 → 2 → EXIT` | L276→L277 (lặp); L276→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-258-WB-01 | P1 | `test_V2_258_c2_loop_zero_iterations` | captured = {}; col = ActionsColumn(actions={}) | assert captured['kwargs']['exclude_from_export'] is True; assert col.orderable is False; assert col.actions == {} | L276→thoát hàm (thoát vòng lặp) | Pass |
| V2-258-WB-02 | P2 | `test_V2_258_c2_loop_multiple_iterations` | captured = {}; col = ActionsColumn(actions={'copy': {'color': 'danger'}, 'custom': {'icon': 'bolt', 'url… | assert captured['kwargs']['exclude_from_export'] is False; assert col.orderable is False; assert col.actions['copy']['color'] == 'danger' (+2 assert) | L276→L277 (lặp); L276→thoát hàm (thoát vòng lặp) | Pass |
