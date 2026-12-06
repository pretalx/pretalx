# V2-330 · `AccessCodeView.get_context_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 766–774)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_330_AccessCodeView_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-330-WB-01 | `START → 1 → 2 → EXIT` | L768→L769 (Đúng) |
| P2 | V2-330-WB-02 | `START → 1 → 3 → EXIT` | L768→L774 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-330-WB-01 | P1 | `test_access_code_view_get_context_data[detail]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_330_AccessCodeView_get_context_data.py` | L768→L769 (Đúng) | Pass |
| V2-330-WB-02 | P2 | `test_access_code_view_get_context_data[list]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_330_AccessCodeView_get_context_data.py` | L768→L774 (Sai) | Pass |
