# V2-226 · `RequestRequire.get_help_text` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/forms.py` (dòng 161–181)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_226_RequestRequire_get_help_text.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-226-WB-01 | `START → 1 → 3 → EXIT` | L162→L164 (Sai) |
| P2 | V2-226-WB-02 | `START → 1 → 2 → EXIT` | L162→L163 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-226-WB-01 | P1 | `test_request_require_get_help_text[-5-10-chars-Please write between 5 and 10 characters.]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_226_RequestRequire_get_help_text.py` | L162→L164 (Sai) | Pass |
| V2-226-WB-02 | P2 | `test_request_require_get_help_text[Base-None-None-chars-Base]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_226_RequestRequire_get_help_text.py` | L162→L163 (Đúng) | Pass |
