# U285 · `MailSettingsForm.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/interfaces/forms/config.py` (dòng 86–90)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U285_MailSettingsForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U285-WB-01 | `START → 1 → EXIT` | L89→thoát hàm (Sai) |
| P2 | U285-WB-02 | `START → 1 → 2 → EXIT` | L89→L90 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U285-WB-01 | P1 | initial_password='' | expected_stored=''; expected_initial='' ¦ assert form.stored_password == expected_stored; assert form.fields["smtp_password"].initial == expected_initial | L89→thoát hàm (Sai) | Pass |
| U285-WB-02 | P2 | initial_password='secret' | expected_stored='secret'; expected_initial='************************' ¦ assert form.stored_password == expected_stored; assert form.fields["smtp_password"].initial == expected_initial | L89→L90 (Đúng) | Pass |
