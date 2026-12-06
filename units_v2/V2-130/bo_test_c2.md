# V2-130 · `UserTokenAuthentication.authenticate_credentials` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/auth.py` (dòng 26–46)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_130_UserTokenAuthentication_authenticate_credentials.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-130-WB-01 | `START → 1 → 3 → 4 → EXIT` | L37→L38 (Đúng) |
| P2 | V2-130-WB-02 | `START → 1 → 3 → 5 → 6 → 7 → EXIT` | L37→L40 (Sai); L42→L43 (Đúng) |
| P3 | V2-130-WB-03 | `START → 1 → 3 → 5 → 7 → EXIT` | L37→L40 (Sai); L42→L46 (Sai) |
| P4 | V2-130-WB-04 | `START → 1 → 2 → EXIT` | — |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-130-WB-01 | P1 | `test_V2_130_C2_branch_L37_true_not_organiser` | token = SimpleNamespace(user=SimpleNamespace(id=1), last_used=None, save=MagicMock()); auth = _make_auth(monkeypatch, token=token, is_orga=False); auth.authenticate_credentials('key') | Ném ngoại lệ (pytest.raises(exceptions.AuthenticationFailed, match='Invalid token.')) | L37→L38 (Đúng) | Pass |
| V2-130-WB-02 | P2 | `test_V2_130_C2_branch_L37_false_L42_true` | user = SimpleNamespace(id=2); token = SimpleNamespace(user=user, last_used=None, save=MagicMock()); auth = _make_auth(monkeypatch, token=token, is_orga=True) | assert auth.authenticate_credentials('key') == (user, token); assert token.last_used == FIXED_NOW; token.save.assert_called_once_with(update_fields=['last_used']) | L37→L40 (Sai); L42→L43 (Đúng) | Pass |
| V2-130-WB-03 | P3 | `test_V2_130_C2_branch_L37_false_L42_false` | user = SimpleNamespace(id=3); recent = FIXED_NOW - dt.timedelta(seconds=10); token = SimpleNamespace(user=user, last_used=recent, save=MagicMock()) (+1 thiết lập) | assert auth.authenticate_credentials('key') == (user, token); assert token.last_used == recent; token.save.assert_not_called() | L37→L40 (Sai); L42→L46 (Sai) | Pass |
| V2-130-WB-04 | P4 | `test_V2_130_C2_except_does_not_exist` | auth = _make_auth(monkeypatch, raise_not_found=True); auth.authenticate_credentials('bad') | Ném ngoại lệ (pytest.raises(exceptions.AuthenticationFailed, match='Invalid token.')) | — | Pass |
