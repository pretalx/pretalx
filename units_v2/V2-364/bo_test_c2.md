# V2-364 · `SpeakerLoginInfoForm.save` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/interfaces/forms/auth.py` (dòng 203–209)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_364_SpeakerLoginInfoForm_save.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'EXIT', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-364-WB-01 | `START → 1 → 2 → EXIT` | L205→L206 (Đúng) |
| P2 | V2-364-WB-02 | `START → 1 → EXIT` | L205→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-364-WB-01 | P1 | `test_V2_364_c2_contact_email_changed` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_364_SpeakerLoginInfoForm_save.py` | L205→L206 (Đúng) | Pass |
| V2-364-WB-02 | P2 | `test_V2_364_c2_contact_email_not_changed` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_364_SpeakerLoginInfoForm_save.py` | L205→thoát hàm (Sai) | Pass |
