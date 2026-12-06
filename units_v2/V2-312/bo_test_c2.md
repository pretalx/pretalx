# V2-312 · `TrackTable.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/tables/cfp.py` (dòng 181–185)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_312_TrackTable___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-312-WB-01 | `START → 1 → 2 → EXIT` | L184→L185 (Đúng) |
| P2 | V2-312-WB-02 | `START → 1 → EXIT` | L184→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-312-WB-01 | P1 | `test_track_table_init_attendee_signup_exclude[False-expected_excluded1]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_312_TrackTable___init.py` | L184→L185 (Đúng) | Pass |
| V2-312-WB-02 | P2 | `test_track_table_init_attendee_signup_exclude[True-expected_excluded0]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_312_TrackTable___init.py` | L184→thoát hàm (Sai) | Pass |
