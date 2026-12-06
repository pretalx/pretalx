# V2-371 · `User.delete_files` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/models/user.py` (dòng 262–265)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_371_User_delete_files.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-371-WB-01 | `START → 1 → 3 → EXIT` | L263→L265 (thoát vòng lặp) |
| P2 | V2-371-WB-02 | `START → 1 → 2 → 1 → 3 → EXIT` | L263→L264 (lặp); L263→L265 (thoát vòng lặp) |
| P3 | V2-371-WB-03 | `START → 1 → 2 → 1 → 3 → EXIT` | L263→L264 (lặp); L263→L265 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-371-WB-01 | P1 | `test_V2_371_C2_loop_0_iterations` | u, super_mock = _setup_user(monkeypatch, []) | assert u.delete_files() == 'ok'; super_mock.assert_called_once_with() | L263→L265 (thoát vòng lặp) | Pass |
| V2-371-WB-02 | P2 | `test_V2_371_C2_loop_1_iteration` | pic = SimpleNamespace(delete=MagicMock()); u, super_mock = _setup_user(monkeypatch, [pic]) | assert u.delete_files() == 'ok'; pic.delete.assert_called_once_with(); super_mock.assert_called_once_with() | L263→L264 (lặp); L263→L265 (thoát vòng lặp) | Pass |
| V2-371-WB-03 | P3 | `test_V2_371_C2_loop_2_iterations` | pics = [SimpleNamespace(delete=MagicMock()), SimpleNamespace(delete=MagicMock())]; u, super_mock = _setup_user(monkeypatch, pics) | assert u.delete_files() == 'ok'; super_mock.assert_called_once_with() | L263→L264 (lặp); L263→L265 (thoát vòng lặp) | Pass |
