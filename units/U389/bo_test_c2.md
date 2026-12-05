# U389 · `TalkSlot.frab_slug` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/models/slot.py` (dòng 233–241)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U389_TalkSlot_frab_slug.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U389-WB-01 | `START → 1 → 2 → 1 → 3 → EXIT` | L239→L240 (Đúng); L239→L241 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U389-WB-01 | P1 | Kịch bản dựng trong test: talk slot frab slug with and without cleaned title | assert TalkSlot.frab_slug.func(slot_with_title) == "conf-42-0-hello-world-2025"; assert TalkSlot.frab_slug.func(slot_empty_title) == "conf-43" | L239→L240 (Đúng); L239→L241 (Sai) | Pass |
