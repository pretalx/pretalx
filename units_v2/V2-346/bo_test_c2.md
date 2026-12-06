# V2-346 · `OrganiserDetail.get_context_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/organiser.py` (dòng 336–343)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_346_OrganiserDetail_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-346-WB-01 | `START → 1 → 2 → EXIT` | L338→L341 (Đúng) |
| P2 | V2-346-WB-02 | `START → 1 → 3 → EXIT` | L338→L342 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-346-WB-01 | P1 | `test_organiser_detail_get_context_data_admin_with_organiser` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_346_OrganiserDetail_get_context_data.py` | L338→L341 (Đúng) | Pass |
| V2-346-WB-02 | P2 | `test_organiser_detail_get_context_data_without_delete_button[False-True]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_346_OrganiserDetail_get_context_data.py` | L338→L342 (Sai) | Pass |
