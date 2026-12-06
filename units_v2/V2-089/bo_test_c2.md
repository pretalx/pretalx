# V2-089 · `TalkUpdate.patch` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/schedule.py` (dòng 385–415)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_089_TalkUpdate_patch.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-089-WB-01 | `START → 1 → 2 → 3 → 5 → 6 → 7 → 8 → 10 → EXIT` | L388→L389 (Đúng); L391→L393 (Sai); L400→L401 (Đúng); L402→L405 (Sai) |
| P2 | V2-089-WB-02 | `START → 1 → 2 → 3 → 5 → 6 → 7 → 8 → 9 → EXIT` | L388→L389 (Đúng); L391→L393 (Sai); L400→L401 (Đúng); L402→L403 (Đúng) |
| P3 | V2-089-WB-03 | `START → 1 → 2 → 3 → 5 → 6 → 10 → EXIT` | L388→L389 (Đúng); L391→L393 (Sai); L400→L405 (Sai) |
| P4 | V2-089-WB-04 | `START → 1 → 2 → 3 → 4 → EXIT` | L388→L389 (Đúng); L391→L392 (Đúng) |
| P5 | V2-089-WB-05 | `START → 1 → 11 → EXIT` | L388→L407 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-089-WB-01 | P1 | `test_talk_update_patch_moves_break_skips_empty_description` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_089_TalkUpdate_patch.py` | L388→L389 (Đúng); L391→L393 (Sai); L400→L401 (Đúng); L402→L405 (Sai) | Pass |
| V2-089-WB-02 | P2 | `test_talk_update_patch_moves_break_updates_nonempty_description` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_089_TalkUpdate_patch.py` | L388→L389 (Đúng); L391→L393 (Sai); L400→L401 (Đúng); L402→L403 (Đúng) | Pass |
| V2-089-WB-03 | P3 | `test_talk_update_patch_moves_submission_without_touching_description` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_089_TalkUpdate_patch.py` | L388→L389 (Đúng); L391→L393 (Sai); L400→L405 (Sai) | Pass |
| V2-089-WB-04 | P4 | `test_talk_update_patch_returns_400_when_room_missing` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_089_TalkUpdate_patch.py` | L388→L389 (Đúng); L391→L392 (Đúng) | Pass |
| V2-089-WB-05 | P5 | `test_talk_update_patch_unschedules_when_start_missing` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_089_TalkUpdate_patch.py` | L388→L407 (Sai) | Pass |
