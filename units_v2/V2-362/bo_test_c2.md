# V2-362 · `finalize_registration` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/domain/verification.py` (dòng 324–327)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_362_finalize_registration.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-362-WB-01 | `START → 1 → 2 → EXIT` | L325→L326 (Đúng) |
| P2 | V2-362-WB-02 | `START → 1 → 3 → EXIT` | L325→L327 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-362-WB-01 | P1 | `test_V2_362_c2_promoted_early_return` | send_mock = MagicMock(); user = SimpleNamespace(pk=1) | assert finalize_registration(user, invited_email='a@b.com') is None; send_mock.assert_not_called() | L325→L326 (Đúng) | Pass |
| V2-362-WB-02 | P2 | `test_V2_362_c2_not_promoted_sends_mail` | send_mock = MagicMock(); user = SimpleNamespace(pk=2); ev = SimpleNamespace(slug='ev') | assert finalize_registration(user, event=ev, orga=True) is None; send_mock.assert_called_once_with(user, KIND_VERIFY, event=ev, orga=True) | L325→L327 (Sai) | Pass |
