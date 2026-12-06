# V2-383 · `cancel_signup` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/signup.py` (dòng 101–110)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_383_cancel_signup.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-383-WB-01 | `START → 1 → 2 → EXIT` | L105→L106 (Đúng) |
| P2 | V2-383-WB-02 | `START → 1 → 3 → EXIT` | L105→L107 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-383-WB-01 | P1 | `test_V2_383_C2_L105_true_not_signup` | entered = _patch_atomic(monkeypatch); submission = SimpleNamespace(pk=10); locked = SimpleNamespace(pk=10) (+1 thiết lập) | assert cancel_signup(submission, user=user) is None; assert entered == ['enter', 'exit'] | L105→L106 (Đúng) | Pass |
| V2-383-WB-02 | P2 | `test_V2_383_C2_L105_false_cancels_signup` | entered = _patch_atomic(monkeypatch); submission = SimpleNamespace(pk=10); locked = SimpleNamespace(pk=10) (+3 thiết lập) | assert result is signup; assert entered == ['enter', 'exit']; assert signup.state == AttendeeSignupStates.CANCELED (+2 assert) | L105→L107 (Sai) | Pass |
