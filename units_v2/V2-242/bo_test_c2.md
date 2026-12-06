# V2-242 · `ReadOnlyFlag.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/mixins.py` (dòng 35–38)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_242_ReadOnlyFlag_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-242-WB-01 | `START → 1 → 2 → EXIT` | L36→L37 (Đúng) |
| P2 | V2-242-WB-02 | `START → 1 → 3 → EXIT` | L36→L38 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-242-WB-01 | P1 | `test_V2_242_C2_branch_L36_true_read_only` | form = _DummyForm(read_only=True); form.clean() | Ném ngoại lệ (pytest.raises(forms.ValidationError)); assert 'You are trying to change read-only data.' in str(exc_info.value) | L36→L37 (Đúng) | Pass |
| V2-242-WB-02 | P2 | `test_V2_242_C2_branch_L36_false_not_read_only` | form = _DummyForm(read_only=False) | assert form.clean() == {'cleaned': True} | L36→L38 (Sai) | Pass |
