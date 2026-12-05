# U159 · `daterange_es` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/text/daterange.py` (dòng 37–59)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U159_daterange_es.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U159-WB-01 | `START → 1 → 3 → 5 → 7 → EXIT` | L38→L44 (Sai); L44→L51 (Sai); L51→L59 (Sai) |
| P2 | U159-WB-02 | `START → 1 → 2 → EXIT` | L38→L43 (Đúng) |
| P3 | U159-WB-03 | `START → 1 → 3 → 4 → EXIT` | L38→L44 (Sai); L44→L45 (Đúng) |
| P4 | U159-WB-04 | `START → 1 → 3 → 5 → 6 → EXIT` | L38→L44 (Sai); L44→L51 (Sai); L51→L52 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U159-WB-01 | P1 | Kịch bản dựng trong test: different year | assert daterange_es(date(2025, 12, 31), date(2026, 1, 2)) == "" | L38→L44 (Sai); L44→L51 (Sai); L51→L59 (Sai) | Pass |
| U159-WB-02 | P2 | Kịch bản dựng trong test: same day | assert result == "2025-05-10:DATE_FORMAT" | L38→L43 (Đúng) | Pass |
| U159-WB-03 | P3 | Kịch bản dựng trong test: same month | assert result == "10 - 12 de May de 2025" | L38→L44 (Sai); L44→L45 (Đúng) | Pass |
| U159-WB-04 | P4 | Kịch bản dựng trong test: same year different month | assert result == "30 de May - 2 de June de 2025" | L38→L44 (Sai); L44→L51 (Sai); L51→L52 (Đúng) | Pass |
