# U226 · `TiebreakerOrderingFilter.get_ordering` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/filters/ordering.py` (dòng 11–18)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U226_TiebreakerOrderingFilter_get_ordering.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U226-WB-01 | `START → 1 → 2 → EXIT` | L14→L17 (Đúng) |
| P2 | U226-WB-02 | `START → 1 → 3 → EXIT` | L14→L18 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U226-WB-01 | P1 | super_ordering=None; pk_name='id'; pk_attname='id' | expected=['pk'] ¦ assert result == expected | L14→L17 (Đúng) | Pass |
| U226-WB-02 | P2 | super_ordering=['-pk']; pk_name='id'; pk_attname='id' | expected=['-pk'] ¦ assert result == expected | L14→L18 (Sai) | Pass |
