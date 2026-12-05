# U282 · `EventWizardOrganiserForm.submitted_organiser` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/interfaces/forms/event.py` (dòng 504–512)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U282_EventWizardOrganiserForm_submitted_organiser.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U282-WB-01 | `START → 1 → 2 → 1 → 3 → EXIT` | L505→L506 (Đúng); L505→L507 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U282-WB-01 | P1 | Kịch bản dựng trong test: event wizard organiser form submitted organiser | assert form.submitted_organiser is None; assert form.submitted_organiser == "cleaned:org-1" | L505→L506 (Đúng); L505→L507 (Sai) | Pass |
