# V2-312 · `TrackTable.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/tables/cfp.py` (dòng 181–185)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_312_TrackTable___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-312-WB-01 | `START → 1 → EXIT` | L184→thoát hàm (Sai) |
| P2 | V2-312-WB-02 | `START → 1 → 2 → EXIT` | L184→L185 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-312-WB-01 | P1 | `test_track_table_init_attendee_signup_exclude[True-expected_excluded0]` | Tham số (attendee_signup, expected_excluded) = (True, []); event = SimpleNamespace(get_feature_flag=lambda flag: attendee_signup); table = TrackTable(event=event) | assert table.exclude == expected_excluded | L184→thoát hàm (Sai) | Pass |
| V2-312-WB-02 | P2 | `test_track_table_init_attendee_signup_exclude[False-expected_excluded1]` | Tham số (attendee_signup, expected_excluded) = (False, ['attendee_signup_required']); event = SimpleNamespace(get_feature_flag=lambda flag: attendee_signup); table = TrackTable(event=event) | assert table.exclude == expected_excluded | L184→L185 (Đúng) | Pass |
