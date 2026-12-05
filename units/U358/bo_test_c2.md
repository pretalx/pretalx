# U358 · `RemoveSpeakerForm.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/forms/submission.py` (dòng 45–48)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U358_RemoveSpeakerForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U358-WB-01 | `START → 1 → 2 → 1 → EXIT` | L47→L48 (Đúng); L47→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U358-WB-01 | P1 | Kịch bản dựng trong test: remove speaker form init keeps or pops delete profile | assert "delete_profile" not in form_without_delete.fields; assert "delete_profile" in form_with_delete.fields | L47→L48 (Đúng); L47→thoát hàm (Sai) | Pass |
