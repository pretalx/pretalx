# U259 · `TalkSlotOrgaSerializer.validate_description` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/serializers/schedule.py` (dòng 136–141)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U259_TalkSlotOrgaSerializer_validate_description.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U259-WB-01 | `START → 1 → 3 → EXIT` | L137→L141 (Sai) |
| P2 | U259-WB-02 | `START → 1 → 2 → EXIT` | L137→L138 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U259-WB-01 | P1 | instance=None | assert serializer.validate_description("Coffee break") == "Coffee break" | L137→L141 (Sai) | Pass |
| U259-WB-02 | P2 | Kịch bản dựng trong test: talk slot orga serializer validate description rejects submission slot | assert "no submission associated with the slot" in str(exc_info.value); ném ValidationError | L137→L138 (Đúng) | Pass |
