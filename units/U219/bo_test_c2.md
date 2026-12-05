# U219 · `SpeakerLoginInfoForm.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/interfaces/forms/auth.py` (dòng 185–200)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U219_SpeakerLoginInfoForm_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U219-WB-01 | `START → 1 → 3 → EXIT` | L188→L200 (Sai) |
| P2 | U219-WB-02 | `START → 1 → 2 → EXIT` | L188→L193 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U219-WB-01 | P1 | changed_data=[]; cleaned={}; existing_errors={} | expect_error=False ¦ assert result == cleaned; assert len(added_errors) == 1; assert added_errors[0][0] == "old_password"; … (+2 assert) | L188→L200 (Sai) | Pass |
| U219-WB-02 | P2 | changed_data=['email']; cleaned={}; existing_errors={} | expect_error=True ¦ assert result == cleaned; assert len(added_errors) == 1; assert added_errors[0][0] == "old_password"; … (+2 assert) | L188→L193 (Đúng) | Pass |
