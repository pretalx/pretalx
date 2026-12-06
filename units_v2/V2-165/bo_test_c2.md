# V2-165 · `OrgaCRUDView.get_reverse_kwargs` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/generic.py` (dòng 796–802)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_165_OrgaCRUDView_get_reverse_kwargs.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-165-WB-01 | `START → 1 → 2 → 5 → EXIT` | L798→L799 (Đúng) |
| P2 | V2-165-WB-02 | `START → 1 → 3 → 4 → 5 → EXIT` | L798→L800 (Sai); L800→L801 (Đúng) |
| P3 | V2-165-WB-03 | `START → 1 → 3 → 5 → EXIT` | L798→L800 (Sai); L800→L802 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-165-WB-01 | P1 | `test_c2_branch_event_true` | view = _make_view(event=SimpleNamespace(slug='ev-slug'), organiser=SimpleNamespace(slug='… | assert view.get_reverse_kwargs() == {'base': 1, 'event': 'ev-slug'} | L798→L799 (Đúng) | Pass |
| V2-165-WB-02 | P2 | `test_c2_branch_event_false_organiser_true` | view = _make_view(event=None, organiser=SimpleNamespace(slug='org-slug')) | assert view.get_reverse_kwargs() == {'base': 2, 'organiser': 'org-slug'} | L798→L800 (Sai); L800→L801 (Đúng) | Pass |
| V2-165-WB-03 | P3 | `test_c2_branch_event_false_organiser_false` | view = _make_view(event=None, organiser=None) | assert view.get_reverse_kwargs() == {'base': 3} | L798→L800 (Sai); L800→L802 (Sai) | Pass |
