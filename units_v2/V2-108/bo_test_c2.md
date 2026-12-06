# V2-108 · `datetimerange` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/templatetags/datetimerange.py` (dòng 49–74)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_108_datetimerange.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 12`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-108-WB-01 | `START → 1 → 3 → 5 → 6 → 8 → EXIT` | L50→L52 (Sai); L52→L54 (Sai); L57→L66 (Sai) |
| P2 | V2-108-WB-02 | `START → 1 → 3 → 4 → EXIT` | L50→L52 (Sai); L52→L53 (Đúng) |
| P3 | V2-108-WB-03 | `START → 1 → 2 → EXIT` | L50→L51 (Đúng) |
| P4 | V2-108-WB-04 | `START → 1 → 3 → 5 → 6 → 7 → EXIT` | L50→L52 (Sai); L52→L54 (Sai); L57→L58 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-108-WB-01 | P1 | `test_datetimerange_different_day_uses_spaced_en_dash[end0]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_108_datetimerange.py` | L50→L52 (Sai); L52→L54 (Sai); L57→L66 (Sai) | Pass |
| V2-108-WB-02 | P2 | `test_datetimerange_renders_single_time_when_end_missing` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_108_datetimerange.py` | L50→L52 (Sai); L52→L53 (Đúng) | Pass |
| V2-108-WB-03 | P3 | `test_datetimerange_returns_empty_when_both_missing` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_108_datetimerange.py` | L50→L51 (Đúng) | Pass |
| V2-108-WB-04 | P4 | `test_datetimerange_same_day_uses_en_dash_without_spaces` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_108_datetimerange.py` | L50→L52 (Sai); L52→L54 (Sai); L57→L58 (Đúng) | Pass |
