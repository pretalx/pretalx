# U298 · `set_verification_state` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/domain/verification.py` (dòng 304–321)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U298_set_verification_state.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U298-WB-01 | `START → 1 → 3 → 4 → EXIT` | L305→L312 (Sai); L312→L313 (Đúng) |
| P2 | U298-WB-02 | `START → 1 → 2 → EXIT` | L305→L309 (Đúng) |
| P3 | U298-WB-03 | `START → 1 → 3 → 5 → EXIT` | L305→L312 (Sai); L312→L314 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U298-WB-01 | P1 | Kịch bản dựng trong test: returns early when unchanged | assert result is None; assert calls["saved"] == []; assert calls["logged"] == [] | L305→L312 (Sai); L312→L313 (Đúng) | Pass |
| U298-WB-02 | P2 | Kịch bản dựng trong test: rejects invalid state | assert calls["saved"] == []; assert calls["logged"] == []; ném ValueError | L305→L309 (Đúng) | Pass |
| U298-WB-03 | P3 | initial_state=EmailVerificationState.UNVERIFIED; target_state=EmailVerificationState.VERIFIED | assert user.email_verification_state == target_state; assert calls["saved"] == [{"update_fields": ["email_verification_state"]}]; assert calls["logged"] == [ ( "pretalx.user.email.verification.set", {"person": actor, "orga": True, "data": {"state": target_state}}, ) ] | L305→L312 (Sai); L312→L314 (Sai) | Pass |
