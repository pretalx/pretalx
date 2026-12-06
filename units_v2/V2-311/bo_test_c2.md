# V2-311 · `can_view_speaker_names` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/rules.py` (dòng 8–18)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_311_can_view_speaker_names.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-311-WB-01 | `START → 1 → 2 → EXIT` | L14→L15 (Đúng) |
| P2 | V2-311-WB-02 | `START → 1 → 3 → EXIT` | L14→L16 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-311-WB-01 | P1 | `test_can_view_speaker_names_branches[teams0-phase0-False]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_311_can_view_speaker_names.py` | L14→L15 (Đúng) | Pass |
| V2-311-WB-02 | P2 | `test_can_view_speaker_names_branches[teams1-phase1-True]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_311_can_view_speaker_names.py` | L14→L16 (Sai) | Pass |
