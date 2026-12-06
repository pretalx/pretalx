# V2-278 · `OrgaTableMixin.get_context_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/generic.py` (dòng 744–754)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_278_OrgaTableMixin_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-278-WB-01 | `START → 1 → 2 → 3 → EXIT` | L746→L751 (Đúng) |
| P2 | V2-278-WB-02 | `START → 1 → 3 → EXIT` | L746→L754 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-278-WB-01 | P1 | `test_c2_branch_L746_L751_table_has_page` | page = SimpleNamespace(has_other_pages=lambda: False); paginator = SimpleNamespace(num_pages=1); table = SimpleNamespace(page=page, paginator=paginator) (+1 thiết lập) | assert ctx['flag'] == 'ok'; assert ctx['page_obj'] is page; assert ctx['paginator'] is paginator (+1 assert) | L746→L751 (Đúng) | Pass |
| V2-278-WB-02 | P2 | `test_c2_branch_L746_L754_table_missing_or_unpaginated` | ctx = _make_mixin().get_context_data() | assert ctx['table'] is None; assert 'page_obj' not in ctx; assert 'paginator' not in ctx (+1 assert) | L746→L754 (Sai) | Pass |
