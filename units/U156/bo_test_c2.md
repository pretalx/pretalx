# U156 · `TableFilterSet.values` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/filters.py` (dòng 507–522)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U156_TableFilterSet_values.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 12`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U156-WB-01 | `START → 1 → 2 → 4 → 5 → 4 → 8 → 5 → 7 → EXIT` | L508→L509 (Đúng); L511→L512 (lặp); L511→L522 (thoát vòng lặp); L516→L521 (Sai) |
| P2 | U156-WB-02 | `START → 1 → 3 → 4 → 5 → 4 → 8 → 5 → 6 → EXIT` | L508→L510 (Sai); L511→L512 (lặp); L511→L522 (thoát vòng lặp); L516→L520 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U156-WB-01 | P1 | Kịch bản dựng trong test: table filter set values applies initials when no params present | assert filter_set.values == {"state": "accepted"}; assert f_initial.value == "accepted"; assert f_initial.available_calls == 1 | L508→L509 (Đúng); L511→L512 (lặp); L511→L522 (thoát vòng lặp); L516→L521 (Sai) | Pass |
| U156-WB-02 | P2 | Kịch bản dựng trong test: table filter set values uses empty querydict when unavailable | assert filter_set.values == {"track": ""}; assert f_unavailable.available_calls == 1; assert f_unavailable.parse_calls == [QueryDict()] | L508→L510 (Sai); L511→L512 (lặp); L511→L522 (thoát vòng lặp); L516→L520 (Đúng) | Pass |
