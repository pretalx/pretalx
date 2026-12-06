# V2-315 · `SpeakerTable.render_speaker_type` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/tables/speaker.py` (dòng 318–321)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_315_SpeakerTable_render_speaker_type.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-315-WB-01 | `START → 1 → 3 → EXIT` | L319→L321 (Sai) |
| P2 | V2-315-WB-02 | `START → 1 → 2 → EXIT` | L319→L320 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-315-WB-01 | P1 | `test_speaker_table_render_speaker_type[False-Self-managed]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_315_SpeakerTable_render_speaker_type.py` | L319→L321 (Sai) | Pass |
| V2-315-WB-02 | P2 | `test_speaker_table_render_speaker_type[True-Managed]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_315_SpeakerTable_render_speaker_type.py` | L319→L320 (Đúng) | Pass |
