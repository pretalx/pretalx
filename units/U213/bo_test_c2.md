# U213 · `can_view_speaker_names` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/rules.py` (dòng 8–18)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U213_can_view_speaker_names.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U213-WB-01 | `START → 2 → 3 → EXIT` | L14→L15 (Đúng) |
| P2 | U213-WB-02 | `START → 2 → 4 → EXIT` | L14→L16 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U213-WB-01 | P1 | teams=[namespace(force_hide_speaker_names=True)]; phase=namespace(can_see_speaker_names=True) | expected=False ¦ assert can_view_speaker_names(SimpleNamespace(pk=1), obj) is expected | L14→L15 (Đúng) | Pass |
| U213-WB-02 | P2 | teams=[namespace(force_hide_speaker_names=False)]; phase=namespace(can_see_speaker_names=True) | expected=True ¦ assert can_view_speaker_names(SimpleNamespace(pk=1), obj) is expected | L14→L16 (Sai) | Pass |
