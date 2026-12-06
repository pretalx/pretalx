# V2-353 · `SubmissionContent.object` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 543–551)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_353_SubmissionContent_object.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-353-WB-01 | `START → 1 → 2 → 3 → EXIT` | L549→L550 (Đúng) |
| P2 | V2-353-WB-02 | `START → 1 → 2 → 4 → EXIT` | L549→L551 (Sai) |
| P3 | V2-353-WB-03 | `START → 1 → EXIT` | — |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-353-WB-01 | P1 | `test_c2_branch_L549_to_L550_http404_new_path_returns_none` | view = SubmissionContent(); view.kwargs = {}; view.get_queryset = lambda: object() (+1 thiết lập) | assert view.object is None | L549→L550 (Đúng) | Pass |
| V2-353-WB-02 | P2 | `test_c2_branch_L549_to_L551_http404_other_path_returns_not_found` | err = Http404('missing'); view = SubmissionContent(); view.kwargs = {'code': 'MISSING'} (+2 thiết lập) | assert view.object is err | L549→L551 (Sai) | Pass |
| V2-353-WB-03 | P3 | `test_c2_try_succeeds_returns_submission` | sub = SimpleNamespace(pk=9, code='XYZ'); view = SubmissionContent(); view.kwargs = {'code': 'XYZ'} (+2 thiết lập) | assert view.object is sub | — | Pass |
