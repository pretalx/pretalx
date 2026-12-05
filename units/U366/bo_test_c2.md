# U366 · `SpeakerTable.render_speaker_type` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/tables/speaker.py` (dòng 318–321)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U366_SpeakerTable_render_speaker_type.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U366-WB-01 | `START → 1 → 3 → EXIT` | L319→L321 (Sai) |
| P2 | U366-WB-02 | `START → 1 → 2 → EXIT` | L319→L320 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U366-WB-01 | P1 | is_managed=False | expected='Self-managed' ¦ assert str(table.render_speaker_type(record)) == expected | L319→L321 (Sai) | Pass |
| U366-WB-02 | P2 | is_managed=True | expected='Managed' ¦ assert str(table.render_speaker_type(record)) == expected | L319→L320 (Đúng) | Pass |
