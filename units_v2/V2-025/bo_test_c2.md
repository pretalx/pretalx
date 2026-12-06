# V2-025 · `TableExportViewData.get` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/exports.py` (dòng 162–190)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_025_TableExportViewData_get.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = 21`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-025-WB-01 | `START → 1 → 2 → EXIT` | L167→L168 (Đúng) |
| P2 | V2-025-WB-02 | `START → 1 → 3 → 4 → EXIT` | L167→L169 (Sai); L170→L171 (Đúng) |
| P3 | V2-025-WB-03 | `START → 1 → 3 → 5 → 9 → 11 → 12 → EXIT` | L167→L169 (Sai); L170→L172 (Sai); L176→L183 (Sai); L183→L188 (Sai); L188→L189 (Đúng) |
| P4 | V2-025-WB-04 | `START → 1 → 3 → 5 → 6 → 7 → 6 → 9 → 10 → 11 → 13 → EXIT ; START → 1 → 3 → 5 → 6 → 7 → 8 → 6 → 9 → 10 → 11 → 13 → EXIT` | L167→L169 (Sai); L170→L172 (Sai); L176→L177 (Đúng); L177→L178 (lặp); L177→L183 (thoát vòng lặp); L178→L177 (Sai); L178→L182 (Đúng); L183→L184 (Đúng); L188→L190 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-025-WB-01 | P1 | `test_c2_L167_true_cannot_export` | view, req = _setup(monkeypatch, can_export_val=False); TableExportViewData.get(view, req) | Ném ngoại lệ (pytest.raises(Http404)) | L167→L168 (Đúng) | Pass |
| V2-025-WB-02 | P2 | `test_c2_L167_false_L170_true_no_list_url` | view, req = _setup(monkeypatch, list_url=None); TableExportViewData.get(view, req) | Ném ngoại lệ (pytest.raises(Http404)) | L167→L169 (Sai); L170→L171 (Đúng) | Pass |
| V2-025-WB-03 | P3 | `test_c2_L176_false_L183_false_L188_true` | view, req = _setup(monkeypatch, filterset=None, ordering=[]); resp = TableExportViewData.get(view, req) | assert resp['Location'] == '/orga/list/' | L167→L169 (Sai); L170→L172 (Sai); L176→L183 (Sai); L183→L188 (Sai); L188→L189 (Đúng) | Pass |
| V2-025-WB-04 | P4 | `test_c2_L176_true_L177_loop_L178_true_and_false_L183_true_L188_false` | f_add = SimpleNamespace(param='a', get_initial=lambda: 'init_a'); f_skip = SimpleNamespace(param='b', get_initial=lambda: None); fs = SimpleNamespace(filters={'a': f_add, 'b': f_skip}) (+3 thiết lập) | assert f'a={EMPTY_VALUE}' in loc; assert 'b=' not in loc; assert 'sort=title' in loc | L167→L169 (Sai); L170→L172 (Sai); L176→L177 (Đúng); L177→L178 (lặp); L177→L183 (thoát vòng lặp); L178→L177 (Sai); L178→L182 (Đúng); L183→L184 (Đúng); L188→L190 (Sai) | Pass |
