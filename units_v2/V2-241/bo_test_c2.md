# V2-241 · `AvailabilitiesField.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 505–515)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_241_AvailabilitiesField___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-241-WB-01 | `START → 1 → 2 → 3 → EXIT` | L512→L513 (Đúng) |
| P2 | V2-241-WB-02 | `START → 1 → 3 → EXIT` | L512→L515 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-241-WB-01 | P1 | `test_V2_241_C2_branch_L512_true_serializes_initial` | super_kwargs = {}; ev = SimpleNamespace(id=1); inst = SimpleNamespace(id=2) (+1 thiết lập) | assert field.event is ev; assert field.instance is inst; assert field.resolution == 30 (+2 assert) | L512→L513 (Đúng) | Pass |
| V2-241-WB-02 | P2 | `test_V2_241_C2_branch_L512_false_skips_serialize` | super_kwargs = {}; AvailabilitiesField(event=None, instance=None, help_text='custom') | assert 'initial' not in super_kwargs; assert super_kwargs['help_text'] == 'custom' | L512→L515 (Sai) | Pass |
