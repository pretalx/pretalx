# U082 · `_overlapping_pks` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/domain/warnings.py` (dòng 239–261)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U082_overlapping_pks.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 24`, `V(G) = 10`, `C2 = 18/18 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U082-WB-01 | `START → 1 → 2 → 1 → 7 → 2 → 3 → 2 → 6 → 3 → 2 → 3 → 4 → 3 → 4 → 5 → 7 → 8 → 7 → EXIT → 8 → 9 → 8 → 10 → 7 → 10 → 11 → 12 → 11 → 13 → 10 → 13 → 14 → EXIT` | L246→L247 (Đúng); L246→L253 (Sai); L247→L248 (lặp); L247→L252 (thoát vòng lặp); L248→L247 (thoát vòng lặp); L248→L249 (lặp); L249→L248 (Sai); L249→L250 (Đúng); L253→L254 (lặp); L253→thoát hàm (thoát vòng lặp); L254→L255 (Đúng); L254→L256 (Sai); L256→L253 (thoát vòng lặp); L256→L257 (lặp); L257→L258 (Đúng); L257→L259 (Sai); L259→L256 (Sai); L259→L260 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U082-WB-01 | P1 | Kịch bản dựng trong test: full scan and subset scan | assert list(warnings_domain._overlapping_pks(entries, None)) == [1, 2]; assert list(warnings_domain._overlapping_pks(entries, {1, 3})) == [1]; assert list(warnings_domain._overlapping_pks(entries, {3})) == [] | L246→L247 (Đúng); L246→L253 (Sai); L247→L248 (lặp); L247→L252 (thoát vòng lặp); L248→L247 (thoát vòng lặp); L248→L249 (lặp); L249→L248 (Sai); L249→L250 (Đúng); L253→L254 (lặp); L253→thoát hàm (thoát vòng lặp); L254→L255 (Đúng); L254→L256 (Sai); L256→L253 (thoát vòng lặp); L256→L257 (lặp); L257→L258 (Đúng); L257→L259 (Sai); L259→L256 (Sai); L259→L260 (Đúng) | Pass |
