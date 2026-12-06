# V2-355 · `Anonymise.get_context_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 899–911)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_355_Anonymise_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-355-WB-01 | `START → 1 → 2 → 3 → EXIT` | L902→L903 (Đúng) |
| P2 | V2-355-WB-02 | `START → 1 → 3 → EXIT` | L902→L911 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-355-WB-01 | P1 | `test_V2_355_c2_with_next_unanonymised` | base_cls = Anonymise.__bases__[0]; view = object.__new__(Anonymise); view.__dict__['next_unanonymised'] = SimpleNamespace(pk=1) (+1 thiết lập) | assert ctx['base'] is True; assert ctx['k'] == 1; assert len(ctx['submit_buttons']) == 2 (+3 assert) | L902→L903 (Đúng) | Pass |
| V2-355-WB-02 | P2 | `test_V2_355_c2_without_next_unanonymised` | base_cls = Anonymise.__bases__[0]; view = object.__new__(Anonymise); view.__dict__['next_unanonymised'] = None (+1 thiết lập) | assert len(ctx['submit_buttons']) == 1; assert ctx['submit_buttons'][0].value == 'save' | L902→L911 (Sai) | Pass |
