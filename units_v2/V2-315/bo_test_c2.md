# V2-315 · `SpeakerTable.render_speaker_type` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/tables/speaker.py` (dòng 318–321)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_315_SpeakerTable_render_speaker_type.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-315-WB-01 | `START → 1 → 2 → EXIT` | L319→L320 (Đúng) |
| P2 | V2-315-WB-02 | `START → 1 → 3 → EXIT` | L319→L321 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-315-WB-01 | P1 | `test_speaker_table_render_speaker_type[True-Managed]` | Tham số (is_managed, expected) = (True, 'Managed'); table = SpeakerTable.__new__(SpeakerTable); record = SimpleNamespace(is_managed=is_managed) | assert str(table.render_speaker_type(record)) == expected | L319→L320 (Đúng) | Pass |
| V2-315-WB-02 | P2 | `test_speaker_table_render_speaker_type[False-Self-managed]` | Tham số (is_managed, expected) = (False, 'Self-managed'); table = SpeakerTable.__new__(SpeakerTable); record = SimpleNamespace(is_managed=is_managed) | assert str(table.render_speaker_type(record)) == expected | L319→L321 (Sai) | Pass |
