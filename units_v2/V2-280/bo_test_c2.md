# V2-280 · `OrgaCRUDView.form_valid` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/generic.py` (dòng 823–826)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_280_OrgaCRUDView_form_valid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-280-WB-01 | `START → 1 → 2 → 3 → EXIT` | L824→L825 (Đúng) |
| P2 | V2-280-WB-02 | `START → 1 → 3 → EXIT` | L824→L826 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-280-WB-01 | P1 | `test_c2_branch_event_true` | calls, sentinel = _stub_deps(monkeypatch); event = SimpleNamespace(slug='ev'); view = OrgaCRUDView() (+3 thiết lập) | assert res is sentinel; assert form.instance.event is event; assert calls == [(form, {'commit': True})] | L824→L825 (Đúng) | Pass |
| V2-280-WB-02 | P2 | `test_c2_branch_event_false` | calls, sentinel = _stub_deps(monkeypatch); view = OrgaCRUDView(); view.request = SimpleNamespace(event=None) (+2 thiết lập) | assert res is sentinel; assert form.instance.event == 'keep'; assert calls == [(form, {})] | L824→L826 (Sai) | Pass |
