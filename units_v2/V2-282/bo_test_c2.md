# V2-282 · `has_event_access_perm` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 153–157)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_282_has_event_access_perm.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-282-WB-01 | `START → 1 → 2 → EXIT` | L154→L155 (Đúng) |
| P2 | V2-282-WB-02 | `START → 1 → 3 → EXIT` | L154→L156 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-282-WB-01 | P1 | `test_c2_branch_request_user_has_perm_true` | get_user = MagicMock(); req = SimpleNamespace(user=SimpleNamespace(has_perm=lambda p, o: True)) | assert has_event_access_perm(req, 'perm', 'obj') is True; get_user.assert_not_called() | L154→L155 (Đúng) | Pass |
| V2-282-WB-02 | P2 | `test_c2_branch_request_user_has_perm_false_fallback_cases` | req = SimpleNamespace(user=SimpleNamespace(has_perm=lambda p, o: False)) | assert has_event_access_perm(req, 'perm', 'obj') is False; assert has_event_access_perm(req, 'perm', 'obj') is True | L154→L156 (Sai) | Pass |
