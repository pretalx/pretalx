# V2-276 · `CRUDView.reverse` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/generic.py` (dòng 494–498)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_276_CRUDView_reverse.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-276-WB-01 | `START → 1 → 2 → 3 → EXIT` | L496→L497 (Đúng) |
| P2 | V2-276-WB-02 | `START → 1 → 3 → EXIT` | L496→L498 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-276-WB-01 | P1 | `test_c2_branch_L496_L497_with_namespace` | calls = []; obj = SimpleNamespace(pk=3); view = SimpleNamespace(url_name='item', namespace='orga', get_reverse_kwargs=MagicMock(re… | assert CRUDView.reverse(view, 'edit', instance=obj) == '/ns/url'; assert calls == [('orga:item.edit', {'pk': 3})]; view.get_reverse_kwargs.assert_called_once_with('edit', obj) | L496→L497 (Đúng) | Pass |
| V2-276-WB-02 | P2 | `test_c2_branch_L496_L498_without_namespace` | calls = []; view = SimpleNamespace(url_name='item', namespace=None, get_reverse_kwargs=MagicMock(retu… | assert CRUDView.reverse(view, 'list') == '/plain/url'; assert calls == [('item.list', {})]; view.get_reverse_kwargs.assert_called_once_with('list', None) | L496→L498 (Sai) | Pass |
