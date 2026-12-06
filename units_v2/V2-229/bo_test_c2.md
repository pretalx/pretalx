# V2-229 · `SubmissionsListView.drafts` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 249–259)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_229_SubmissionsListView_drafts.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-229-WB-01 | `START → 1 → 2 → 4 → EXIT` | L257→L259 (thoát vòng lặp) |
| P2 | V2-229-WB-02 | `START → 1 → 2 → 3 → 2 → 4 → EXIT` | L257→L258 (lặp); L257→L259 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-229-WB-01 | P1 | `test_submissions_list_view_drafts_empty_loop` | _stub_submission(monkeypatch, []); view = SubmissionsListView.__new__(SubmissionsListView); view.request = SimpleNamespace(event=object(), user=object()) | assert view.drafts == [] | L257→L259 (thoát vòng lặp) | Pass |
| V2-229-WB-02 | P2 | `test_submissions_list_view_drafts_non_empty_loop` | d1, d2 = (SimpleNamespace(event=None), SimpleNamespace(event=None)); _stub_submission(monkeypatch, [d1, d2]); event = object() (+3 thiết lập) | assert res == [d1, d2]; assert d1.event is event and d2.event is event | L257→L258 (lặp); L257→L259 (thoát vòng lặp) | Pass |
