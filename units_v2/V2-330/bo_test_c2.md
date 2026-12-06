# V2-330 · `AccessCodeView.get_context_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 766–774)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_330_AccessCodeView_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-330-WB-01 | `START → 1 → 3 → EXIT` | L768→L774 (Sai) |
| P2 | V2-330-WB-02 | `START → 1 → 2 → 3 → EXIT` | L768→L769 (Đúng) |
| P3 | V2-330-WB-03 | `START → 1 → 2 → 3 → EXIT` | L768→L769 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-330-WB-01 | P1 | `test_access_code_view_get_context_data[list]` | Tham số (action) = 'detail'; qs = SimpleNamespace(exclude=lambda **kw: SimpleNamespace(with_sorted_speakers=lambda: ['…; view = AccessCodeView(); view.action = action (+2 thiết lập) | assert ctx['submissions'] == ['sub1']; assert 'submissions' not in ctx | L768→L774 (Sai) | Pass |
| V2-330-WB-02 | P2 | `test_access_code_view_get_context_data[detail]` | Tham số (action) = 'update'; qs = SimpleNamespace(exclude=lambda **kw: SimpleNamespace(with_sorted_speakers=lambda: ['…; view = AccessCodeView(); view.action = action (+2 thiết lập) | assert ctx['submissions'] == ['sub1']; assert 'submissions' not in ctx | L768→L769 (Đúng) | Pass |
| V2-330-WB-03 | P3 | `test_access_code_view_get_context_data[update]` | Tham số (action) = 'list'; qs = SimpleNamespace(exclude=lambda **kw: SimpleNamespace(with_sorted_speakers=lambda: ['…; view = AccessCodeView(); view.action = action (+2 thiết lập) | assert ctx['submissions'] == ['sub1']; assert 'submissions' not in ctx | L768→L769 (Đúng) | Pass |
