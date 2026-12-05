# U339 · `TableFilterSet.filtered_count` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/filters.py` (dòng 602–605)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U339_TableFilterSet_filtered_count.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U339-WB-01 | `START → 1 → 3 → EXIT` | L603→L605 (Sai) |
| P2 | U339-WB-02 | `START → 1 → 2 → EXIT` | L603→L604 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U339-WB-01 | P1 | Kịch bản dựng trong test: table filter set filtered count delegates to queryset count | assert filter_set.filtered_count == 7 | L603→L605 (Sai) | Pass |
| U339-WB-02 | P2 | Kịch bản dựng trong test: table filter set filtered count returns zero when none | assert filter_set.filtered_count == 0 | L603→L604 (Đúng) | Pass |
