# U301 · `SpeakerAvailabilityForm.save` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/interfaces/forms/profile.py` (dòng 200–209)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U301_SpeakerAvailabilityForm_save.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U301-WB-01 | `START → 1 → 3 → EXIT` | L201→L206 (Sai) |
| P2 | U301-WB-02 | `START → 1 → 2 → EXIT` | L201→L205 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U301-WB-01 | P1 | Kịch bản dựng trong test: speaker availability form save persists availabilities | assert result is speaker; assert field.saved_calls == [(speaker, ["slot-1"])] | L201→L206 (Sai) | Pass |
| U301-WB-02 | P2 | Kịch bản dựng trong test: speaker availability form save returns none when uncleaned or missing field | assert form.save() is None | L201→L205 (Đúng) | Pass |
