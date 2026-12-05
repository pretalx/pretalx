# U122 · `serialize_slot` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/schedule.py` (dòng 243–277)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U122_serialize_slot.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U122-WB-01 | `START → 1 → 2 → EXIT` | L245→L246 (Đúng) |
| P2 | U122-WB-02 | `START → 1 → 3 → EXIT` | L245→L277 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U122-WB-01 | P1 | Kịch bản dựng trong test: with submission full fields | assert result["base"] is True; assert result["id"] == 11; assert result["speakers"] == [{"name": "Ada"}]; … (+6 assert) | L245→L246 (Đúng) | Pass |
| U122-WB-02 | P2 | Kịch bản dựng trong test: without submission | assert result == {"id": 5, "break": True} | L245→L277 (Sai) | Pass |
