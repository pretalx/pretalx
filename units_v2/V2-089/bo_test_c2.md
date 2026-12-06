# V2-089 · `TalkUpdate.patch` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/schedule.py` (dòng 385–415)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_089_TalkUpdate_patch.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-089-WB-01 | `START → 1 → 2 → 4 → 7 → 9 → EXIT` | L388→L389 (Đúng); L391→L393 (Sai); L400→L405 (Sai) |
| P2 | V2-089-WB-02 | `START → 1 → 8 → 9 → EXIT` | L388→L407 (Sai) |
| P3 | V2-089-WB-03 | `START → 1 → 2 → 3 → EXIT` | L388→L389 (Đúng); L391→L392 (Đúng) |
| P4 | V2-089-WB-04 | `START → 1 → 2 → 4 → 5 → 6 → 7 → 9 → EXIT` | L388→L389 (Đúng); L391→L393 (Sai); L400→L401 (Đúng); L402→L403 (Đúng) |
| P5 | V2-089-WB-05 | `START → 1 → 2 → 4 → 5 → 7 → 9 → EXIT` | L388→L389 (Đúng); L391→L393 (Sai); L400→L401 (Đúng); L402→L405 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-089-WB-01 | P1 | `test_talk_update_patch_moves_submission_without_touching_description` | talk = SimpleNamespace(pk=3, room=SimpleNamespace(pk=2), submission=SimpleNamespace(pk=99…; room = SimpleNamespace(pk=5); view, event = _make_talk_update_view(talk, room=room) (+6 thiết lập) | assert response.status_code == 200; assert json.loads(response.content) == {'id': 3} | L388→L389 (Đúng); L391→L393 (Sai); L400→L405 (Sai) | Pass |
| V2-089-WB-02 | P2 | `test_talk_update_patch_unschedules_when_start_missing` | talk = SimpleNamespace(pk=4, schedule=SimpleNamespace(pk=10)); view, event = _make_talk_update_view(talk); rf = RequestFactory() (+6 thiết lập) | assert response.status_code == 200; assert unscheduled == [talk] | L388→L407 (Sai) | Pass |
| V2-089-WB-03 | P3 | `test_talk_update_patch_returns_400_when_room_missing` | talk = SimpleNamespace(pk=1, room=SimpleNamespace(pk=2)); view, event = _make_talk_update_view(talk, room=None); rf = RequestFactory() (+5 thiết lập) | assert response.status_code == 400; assert json.loads(response.content) == {'error': 'Room unavailable.'} | L388→L389 (Đúng); L391→L392 (Đúng) | Pass |
| V2-089-WB-04 | P4 | `test_talk_update_patch_moves_break_updates_nonempty_description` | saved = []; talk = SimpleNamespace(pk=1, room=SimpleNamespace(pk=2), submission=None, description='Ol…; room = SimpleNamespace(pk=2) (+8 thiết lập) | assert response.status_code == 200; assert len(moved) == 1; assert str(talk.description) == 'Lunch' (+2 assert) | L388→L389 (Đúng); L391→L393 (Sai); L400→L401 (Đúng); L402→L403 (Đúng) | Pass |
| V2-089-WB-05 | P5 | `test_talk_update_patch_moves_break_skips_empty_description` | saved = []; talk = SimpleNamespace(pk=2, room=SimpleNamespace(pk=2), submission=None, description='Ke…; room = SimpleNamespace(pk=2) (+7 thiết lập) | assert response.status_code == 200; assert talk.description == 'Keep'; assert saved == [] | L388→L389 (Đúng); L391→L393 (Sai); L400→L401 (Đúng); L402→L405 (Sai) | Pass |
