# U348 · `Filterable.filterset` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 84–94)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U348_Filterable_filterset.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U348-WB-01 | `START → 1 → 3 → EXIT` | L87→L89 (Sai) |
| P2 | U348-WB-02 | `START → 1 → 2 → EXIT` | L87→L88 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U348-WB-01 | P1 | Kịch bản dựng trong test: builds table filterset | assert isinstance(result, FakeTableFilterSet); assert captured["filters"] == ["filter-a"]; assert captured["data"] == request.GET; … (+1 assert) | L87→L89 (Sai) | Pass |
| U348-WB-02 | P2 | Kịch bản dựng trong test: returns none when no filters | assert view.filterset is None | L87→L88 (Đúng) | Pass |
