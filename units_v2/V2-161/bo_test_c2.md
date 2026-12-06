# V2-161 · `PretalxTable.configuration_form` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/table.py` (dòng 374–383)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_161_PretalxTable_configuration_form.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-161-WB-01 | `START → 1 → 2 → EXIT` | L375→L376 (Đúng) |
| P2 | V2-161-WB-02 | `START → 1 → 3 → 4 → EXIT` | L375→L377 (Sai); L380→L381 (Đúng) |
| P3 | V2-161-WB-03 | `START → 1 → 3 → 5 → EXIT` | L375→L377 (Sai); L380→L383 (Sai) |
| P4 | V2-161-WB-04 | `START → 1 → 3 → 5 → EXIT` | L375→L377 (Sai); L380→L383 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-161-WB-01 | P1 | `test_c2_l375_true_not_configurable` | form_cls = MagicMock(); tbl = SimpleNamespace(configurable=False, default_columns=['a'], available_columns=['b']) | assert PretalxTable.configuration_form.func(tbl) is None; form_cls.assert_not_called() | L375→L376 (Đúng) | Pass |
| V2-161-WB-02 | P2 | `test_c2_l380_true_no_columns` | form_cls = MagicMock(); tbl = SimpleNamespace(configurable=True, default_columns=None, available_columns=[]) | assert PretalxTable.configuration_form.func(tbl) is None; form_cls.assert_not_called() | L375→L377 (Sai); L380→L381 (Đúng) | Pass |
| V2-161-WB-03 | P3 | `test_c2_l380_false_has_default_columns` | sentinel = object(); form_cls = MagicMock(return_value=sentinel); tbl = SimpleNamespace(configurable=True, default_columns=['title'], available_columns=[]) | assert PretalxTable.configuration_form.func(tbl) is sentinel; form_cls.assert_called_once_with(table=tbl) | L375→L377 (Sai); L380→L383 (Sai) | Pass |
| V2-161-WB-04 | P4 | `test_c2_l380_false_has_hidden_columns` | sentinel = object(); form_cls = MagicMock(return_value=sentinel); tbl = SimpleNamespace(configurable=True, default_columns=[], available_columns=['hidden1'… | assert PretalxTable.configuration_form.func(tbl) is sentinel; form_cls.assert_called_once_with(table=tbl) | L375→L377 (Sai); L380→L383 (Sai) | Pass |
