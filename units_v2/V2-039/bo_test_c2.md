# V2-039 · `SpeakerMergeForm.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/interfaces/forms/profile.py` (dòng 250–316)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_039_SpeakerMergeForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 21`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-039-WB-01 | `START → 1 → 2 → 3 → 4 → 5 → 2 → 6 → 7 → 8 → 9 → 10 → 11 → 12 → 13 → 11 → EXIT ; START → 1 → 2 → 3 → 5 → 2 → 6 → 7 → 8 → 9 → 10 → 11 → 12 → 14 → 11 → EXIT` | L257→L258 (lặp); L257→L274 (thoát vòng lặp); L260→L261 (Đúng); L260→L263 (Sai); L274→L275 (Đúng); L284→L285 (Đúng); L305→L306 (lặp); L305→thoát hàm (thoát vòng lặp); L308→L309 (Đúng); L308→L310 (Sai) |
| P2 | V2-039-WB-02 | `START → 1 → 2 → 3 → 4 → 5 → 2 → 6 → 8 → 10 → 11 → EXIT ; START → 1 → 2 → 3 → 5 → 2 → 6 → 8 → 10 → 11 → EXIT` | L257→L258 (lặp); L257→L274 (thoát vòng lặp); L260→L261 (Đúng); L260→L263 (Sai); L274→L282 (Sai); L284→L292 (Sai); L305→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-039-WB-01 | P1 | `test_speaker_merge_form_init_populates_diff_items` | event = _make_event(locales=('en', 'de'), named_locales=(('en', 'English'), ('de', 'Germa…; questions = [SimpleNamespace(pk=1, question='Dietary?'), SimpleNamespace(pk=2, question='…; merged = SimpleNamespace(event=even… | assert 'name' in item_names; assert 'biography' in item_names; assert 'email' in item_names (+6 assert) | L257→L258 (lặp); L257→L274 (thoát vòng lặp); L260→L261 (Đúng); L260→L263 (Sai); L274→L275 (Đúng); L284→L285 (Đúng); L305→L306 (lặp); L305→thoát hàm (thoát vòng lặp); L308→L309 (Đúng); L308→L310 (Sai) | Pass |
| V2-039-WB-02 | P2 | `test_speaker_merge_form_init_omits_picture_and_availability_when_empty` | event = _make_event(); empty_answers = SimpleNamespace(filter=lambda **kwargs: SimpleNamespace(select_related=la…; merged = SimpleNamespace(event=event, name='', biography='', email='', locale='', profile… (+2 thiết lập) | assert form.items == [] | L257→L258 (lặp); L257→L274 (thoát vòng lặp); L260→L261 (Đúng); L260→L263 (Sai); L274→L282 (Sai); L284→L292 (Sai); L305→thoát hàm (thoát vòng lặp) | Pass |
