# U379 · `SpeakerInvite.get_object` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/speaker.py` (dòng 276–280)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U379_SpeakerInvite_get_object.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U379-WB-01 | `START → 1 → 2 → EXIT` | L278→L279 (Đúng) |
| P2 | U379-WB-02 | `START → 1 → 3 → EXIT` | L278→L280 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U379-WB-01 | P1 | Kịch bản dựng trong test: speaker invite get object raises 404 when user exists | ném Http404 | L278→L279 (Đúng) | Pass |
| U379-WB-02 | P2 | Kịch bản dựng trong test: speaker invite get object returns speaker without user | assert view.get_object() is speaker_obj | L278→L280 (Sai) | Pass |
