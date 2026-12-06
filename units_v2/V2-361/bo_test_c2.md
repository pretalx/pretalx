# V2-361 · `correct_unverified_email` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/domain/verification.py` (dòng 270–287)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_361_correct_unverified_email.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-361-WB-01 | `START → 1 → 2 → EXIT` | L271→L272 (Đúng) |
| P2 | V2-361-WB-02 | `START → 1 → 3 → 5 → EXIT` | L271→L275 (Sai) |
| P3 | V2-361-WB-03 | `START → 1 → 3 → 4 → EXIT` | L271→L275 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-361-WB-01 | P1 | `test_V2_361_c2_non_unverified_raises` | _stub_atomic(monkeypatch); user = SimpleNamespace(email_verification_state=EmailVerificationState.VERIFIED, email='a…; correct_unverified_email(user, 'c@d.com') | Ném ngoại lệ (pytest.raises(VerificationError)) | L271→L272 (Đúng) | Pass |
| V2-361-WB-02 | P2 | `test_V2_361_c2_unverified_success` | _stub_atomic(monkeypatch); send_mock = MagicMock(); user = SimpleNamespace(email_verification_state=EmailVerificationState.UNVERIFIED, email=… (+1 thiết lập) | assert user.email == 'new@b.com'; user.save.assert_called_once_with(update_fields=['email']); send_mock.assert_called_once_with(user, KIND_VERIFY, event=None, orga=False, free_pass=True) (+1 assert) | L271→L275 (Sai) | Pass |
| V2-361-WB-03 | P3 | `test_V2_361_c2_validation_error_except` | _stub_atomic(monkeypatch); user = SimpleNamespace(email_verification_state=EmailVerificationState.UNVERIFIED, email=…; correct_unverified_email(user, 'dup@b.com') | Ném ngoại lệ (pytest.raises(PendingEmailTakenError)) | L271→L275 (Sai) | Pass |
