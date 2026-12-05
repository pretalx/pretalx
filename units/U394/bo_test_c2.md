# U394 · `ResourcesFilter.filter` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/filters.py` (dòng 392–396)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U394_ResourcesFilter_filter.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U394-WB-01 | `START → 1 → EXIT` | value = Sai |
| P2 | U394-WB-02 | `START → 1 → EXIT` | value = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U394-WB-01 | P1 | value=False | assert result is qs; assert "submission" in captured["kwargs"]; assert isinstance(query, Exists); … (+2 assert) | value = Sai | Pass |
| U394-WB-02 | P2 | value=True | assert result is qs; assert "submission" in captured["kwargs"]; assert isinstance(query, Exists); … (+2 assert) | value = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
