# V2-186 · `SpeakerInviteForm.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/interfaces/forms/profile.py` (dòng 233–244)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_186_SpeakerInviteForm_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-186-WB-01 | `START → 1 → 2 → 1 → 4 → 2 → 1 → EXIT` | L236→L237 (lặp); L236→L244 (thoát vòng lặp); L237→L236 (Sai) |
| P2 | V2-186-WB-02 | `START → 1 → 2 → 1 → 4 → 2 → 3 → EXIT` | L236→L237 (lặp); L236→L244 (thoát vòng lặp); L237→L238 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-186-WB-01 | P1 | `test_V2_186_C2_01_falsy_values_skip_validation` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_186_SpeakerInviteForm_clean.py` | L236→L237 (lặp); L236→L244 (thoát vòng lặp); L237→L236 (Sai) | Pass |
| V2-186-WB-02 | P2 | `test_V2_186_C2_02_truthy_values_pass_and_raise_validation_error` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_186_SpeakerInviteForm_clean.py` | L236→L237 (lặp); L236→L244 (thoát vòng lặp); L237→L238 (Đúng) | Pass |
