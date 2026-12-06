# V2-091 · `User.get_speaker` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/models/user.py` (dòng 207–236)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_091_User_get_speaker.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 13`, `E = 17`, `V(G) = 6`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-091-WB-01 | `START → 1 → 2 → EXIT` | L214→L215 (Đúng) |
| P2 | V2-091-WB-02 | `START → 1 → 3 → 4 → 5 → EXIT` | L214→L217 (Sai); L217→L218 (Đúng); L219→L220 (Đúng) |
| P3 | V2-091-WB-03 | `START → 1 → 3 → 4 → 6 → 7 → 11 → EXIT` | L214→L217 (Sai); L217→L218 (Đúng); L219→L223 (Sai) |
| P4 | V2-091-WB-04 | `START → 1 → 3 → 6 → 8 → 9 → EXIT` | L214→L217 (Sai); L217→L223 (Sai); L228→L229 (Đúng) |
| P5 | V2-091-WB-05 | `START → 1 → 3 → 6 → 8 → 10 → 11 → EXIT` | L214→L217 (Sai); L217→L223 (Sai); L228→L230 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-091-WB-01 | P1 | `test_c2_L214_true_cache_hit` | cached = SimpleNamespace(pk=1); user = _make_user(cache={5: cached}) | assert User.get_speaker(user, SimpleNamespace(pk=5)) is cached | L214→L215 (Đúng) | Pass |
| V2-091-WB-02 | P2 | `test_c2_L214_false_L217_true_L219_true` | spk = SimpleNamespace(event_id=5); user = _make_user(speakers=[spk]) | assert User.get_speaker(user, SimpleNamespace(pk=5)) is spk; assert user.speaker_cache[5] is spk | L214→L217 (Sai); L217→L218 (Đúng); L219→L220 (Đúng) | Pass |
| V2-091-WB-03 | P3 | `test_c2_L217_true_L219_false_db_found` | db_spk = SimpleNamespace(pk=2); user = _make_user(speakers=[SimpleNamespace(event_id=99)], profiles_return=db_spk); event = SimpleNamespace(pk=5) | assert User.get_speaker(user, event) is db_spk; assert db_spk.user is user and db_spk.event is event | L214→L217 (Sai); L217→L218 (Đúng); L219→L223 (Sai) | Pass |
| V2-091-WB-04 | P4 | `test_c2_L217_false_L228_true_not_create` | user = _make_user(profiles_exc=ObjectDoesNotExist()) | assert User.get_speaker(user, SimpleNamespace(pk=5), create=False) is None | L214→L217 (Sai); L217→L223 (Sai); L228→L229 (Đúng) | Pass |
| V2-091-WB-05 | P5 | `test_c2_L217_false_L228_false_create_new` | user = _make_user(profiles_exc=ObjectDoesNotExist()); created = SimpleNamespace(save=MagicMock()); ctor = MagicMock(return_value=created) (+2 thiết lập) | assert res is created; ctor.assert_called_once_with(event=event, user=user, name='Carol', origin=SpeakerProfileOrigin.CFP); created.save.assert_called_once() (+1 assert) | L214→L217 (Sai); L217→L223 (Sai); L228→L230 (Sai) | Pass |
