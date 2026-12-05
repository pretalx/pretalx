# U064 · `QuestionView.form_valid` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 415–462)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U064_QuestionView_form_valid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 17`, `E = 23`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U064-WB-01 | `START → 1 → 2 → 4 → 5 → 7 → 8 → 10 → 11 → 12 → 13 → EXIT` | L419→L420 (Đúng); L426→L434 (Sai); L434→L435 (Đúng); L435→L437 (Sai); L440→L446 (Sai); L448→L449 (Đúng); L451→L452 (Đúng) |
| P2 | U064-WB-02 | `START → 1 → 2 → 4 → 8 → 9 → 10 → 12 → 14 → EXIT` | L419→L420 (Đúng); L426→L434 (Sai); L434→L439 (Sai); L440→L441 (Đúng); L448→L451 (Sai); L451→L454 (Sai) |
| P3 | U064-WB-03 | `START → 1 → 8 → 10 → 12 → 13 → EXIT` | L419→L439 (Sai); L440→L446 (Sai); L448→L451 (Sai); L451→L452 (Đúng) |
| P4 | U064-WB-04 | `START → 1 → 2 → 4 → 5 → 6 → EXIT` | L419→L420 (Đúng); L426→L434 (Sai); L434→L435 (Đúng); L435→L436 (Đúng) |
| P5 | U064-WB-05 | `START → 1 → 2 → 3 → EXIT` | L419→L420 (Đúng); L426→L427 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U064-WB-01 | P1 | Kịch bản dựng trong test: question view form valid creates and saves options | assert result == "valid-result"; assert len(recorded["save_formset"]) == 1; assert recorded["log"][0][0] == ".create" | L419→L420 (Đúng); L426→L434 (Sai); L434→L435 (Đúng); L435→L437 (Sai); L440→L446 (Sai); L448→L449 (Đúng); L451→L452 (Đúng) | Pass |
| U064-WB-02 | P2 | Kịch bản dựng trong test: question view form valid updates without saving options | assert result == "valid-result"; assert recorded["save_formset"] == []; assert recorded["log"][0][0] == ".update"; … (+1 assert) | L419→L420 (Đúng); L426→L434 (Sai); L434→L439 (Sai); L440→L441 (Đúng); L448→L451 (Sai); L451→L454 (Sai) | Pass |
| U064-WB-03 | P3 | Kịch bản dựng trong test: question view form valid non choice variant | assert result == "valid-result"; assert recorded["save_formset"] == [] | L419→L439 (Sai); L440→L446 (Sai); L448→L451 (Sai); L451→L452 (Đúng) | Pass |
| U064-WB-04 | P4 | Kịch bản dựng trong test: question view form valid rejects invalid formset | assert result == "invalid"; assert recorded["error"] == [] | L419→L420 (Đúng); L426→L434 (Sai); L434→L435 (Đúng); L435→L436 (Đúng) | Pass |
| U064-WB-05 | P5 | Kịch bản dựng trong test: question view form valid rejects options file and changed formset | assert result == "invalid"; assert len(recorded["error"]) == 1 | L419→L420 (Đúng); L426→L427 (Đúng) | Pass |
