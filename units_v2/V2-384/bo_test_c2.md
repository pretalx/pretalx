# V2-384 · `ReviewScoreCategoryForm.get_label_fields` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/forms/review.py` (dòng 181–184)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_384_ReviewScoreCategoryForm_get_label_fields.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-384-WB-01 | `START → 1 → EXIT` | L182→thoát hàm (thoát vòng lặp) |
| P2 | V2-384-WB-02 | `START → 1 → 2 → 1 → EXIT` | L182→L183 (lặp); L182→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-384-WB-01 | P1 | `test_V2_384_C2_L182_loop_zero_times` | form = _FakeForm(label_fields=[], fields={}) | assert list(ReviewScoreCategoryForm.get_label_fields(form)) == [] | L182→thoát hàm (thoát vòng lặp) | Pass |
| V2-384-WB-02 | P2 | `test_V2_384_C2_L182_loop_multiple_times` | form = _FakeForm(label_fields=[{'score': SimpleNamespace(id=3)}, {'score': SimpleNamespac… | assert list(ReviewScoreCategoryForm.get_label_fields(form)) == [('v3', 'l3'), ('v4', 'l4')] | L182→L183 (lặp); L182→thoát hàm (thoát vòng lặp) | Pass |
