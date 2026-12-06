# V2-021 · `post_create_event` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/domain/event.py` (dòng 54–84)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_021_post_create_event.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = 21`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-021-WB-01 | `START → 1 → 2 → 3 → 4 → 5 → 6 → 5 → 8 → 9 → 10 → 11 → 12 → 13 → EXIT ; START → 1 → 2 → 3 → 4 → 5 → 6 → 7 → 5 → 8 → 9 → 10 → 11 → 12 → 13 → EXIT` | L55→L56 (Đúng); L59→L60 (Đúng); L61→L62 (lặp); L61→L65 (thoát vòng lặp); L62→L61 (Sai); L62→L63 (Đúng); L65→L66 (Đúng); L68→L69 (Đúng); L77→L78 (Đúng) |
| P2 | V2-021-WB-02 | `START → 1 → 3 → 4 → 5 → 6 → 5 → 8 → 10 → 12 → EXIT ; START → 1 → 3 → 10 → 12 → EXIT` | L55→L59 (Sai); L59→L60 (Đúng); L59→L68 (Sai); L61→L62 (lặp); L61→L65 (thoát vòng lặp); L62→L61 (Sai); L65→L68 (Sai); L68→L71 (Sai); L77→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-021-WB-01 | P1 | `test_post_create_event_with_all_options_and_no_control_rights` | created_teams = []; processed_images = []; saved_events = [] (+5 thiết lập) | assert cfp.deadline == dt.datetime(2025, 6, 1, 12, 0, tzinfo=dt.timezone.utc); assert len(cfp.saved) == 1; assert event.display_settings == {'schedule': 'grid'} (+5 assert) | L55→L56 (Đúng); L59→L60 (Đúng); L61→L62 (lặp); L61→L65 (thoát vòng lặp); L62→L61 (Sai); L62→L63 (Đúng); L65→L66 (Đúng); L68→L69 (Đúng); L77→L78 (Đúng) | Pass |
| V2-021-WB-02 | P2 | `test_post_create_event_skips_optional_branches_and_existing_rights` | saved_events = []; event = SimpleNamespace(name='PyCon', tz=dt.timezone.utc, cfp=_make_record(deadline=None)…; user = SimpleNamespace(teams=_DummyQS(exists_value=True)) (+2 thiết lập) | assert saved_events == [] | L55→L59 (Sai); L59→L60 (Đúng); L59→L68 (Sai); L61→L62 (lặp); L61→L65 (thoát vòng lặp); L62→L61 (Sai); L65→L68 (Sai); L68→L71 (Sai); L77→thoát hàm (Sai) | Pass |
