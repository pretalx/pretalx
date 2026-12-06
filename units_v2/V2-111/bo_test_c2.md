# V2-111 · `Event.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/models/event.py` (dòng 465–481)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_111_Event_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 10`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-111-WB-01 | `START → 1 → 2 → 3 → 4 → EXIT` | L467→L468 (Đúng); L472→L473 (Đúng) |
| P2 | V2-111-WB-02 | `START → 1 → 2 → 3 → 5 → 6 → EXIT` | L467→L468 (Đúng); L472→L474 (Sai); L474→L475 (Đúng) |
| P3 | V2-111-WB-03 | `START → 1 → 2 → 3 → 5 → EXIT ; START → 1 → 3 → 5 → EXIT` | L467→L468 (Đúng); L467→L469 (Sai); L472→L474 (Sai); L474→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-111-WB-01 | P1 | `test_event_clean_rejects_date_from_after_date_to` | ev = _make_event(date_from=date(2025, 5, 5), date_to=date(2025, 5, 1)); ev.clean() | Ném ngoại lệ (pytest.raises(ValidationError)); assert 'date_from' in exc_info.value.message_dict | L467→L468 (Đúng); L472→L473 (Đúng) | Pass |
| V2-111-WB-02 | P2 | `test_event_clean_rejects_locale_not_in_locales` | ev = _make_event(date_from=date(2025, 5, 1), date_to=date(2025, 5, 2), locale='fr', local…; ev.clean() | Ném ngoại lệ (pytest.raises(ValidationError)); assert 'locale' in exc_info.value.message_dict | L467→L468 (Đúng); L472→L474 (Sai); L474→L475 (Đúng) | Pass |
| V2-111-WB-03 | P3 | `test_event_clean_normalises_slug_and_validates_uniqueness` | calls = []; ev_new = _make_event(slug='MyEvent', adding=True, date_from=date(2025, 5, 1), date_to=dat…; ev_new.clean() (+2 thiết lập) | assert ev_new.slug == 'myevent'; assert calls[0] == ('myevent', None); assert ev_existing.slug == '' (+1 assert) | L467→L468 (Đúng); L467→L469 (Sai); L472→L474 (Sai); L474→thoát hàm (Sai) | Pass |
