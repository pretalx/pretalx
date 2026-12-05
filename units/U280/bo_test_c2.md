# U280 · `LargeResultSetPaginator.page` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/pagination.py` (dòng 56–63)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U280_LargeResultSetPaginator_page.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U280-WB-01 | `START → 1 → 3 → EXIT` | L60→L62 (Sai) |
| P2 | U280-WB-02 | `START → 1 → 2 → EXIT` | L60→L61 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U280-WB-01 | P1 | Kịch bản dựng trong test: large result set paginator page empty first page allowed | assert list(page1.object_list) == []; assert page1.has_next() is False | L60→L62 (Sai) | Pass |
| U280-WB-02 | P2 | Kịch bản dựng trong test: large result set paginator page empty later page raises empty page | ném EmptyPage | L60→L61 (Đúng) | Pass |
