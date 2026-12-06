# V2-201 · `event_speaker_urls` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/agenda/html_export.py` (dòng 93–96)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_201_event_speaker_urls.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-201-WB-01 | `START → 1 → EXIT` | L94→thoát hàm (thoát vòng lặp) |
| P2 | V2-201-WB-02 | `START → 1 → 2 → 1 → EXIT` | L94→L95 (lặp); L94→thoát hàm (thoát vòng lặp) |
| P3 | V2-201-WB-03 | `START → 1 → 2 → 1 → EXIT` | L94→L95 (lặp); L94→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-201-WB-01 | P1 | `test_c2_loop_zero_iterations` | event = SimpleNamespace(speakers=[]) | assert list(event_speaker_urls(event)) == [] | L94→thoát hàm (thoát vòng lặp) | Pass |
| V2-201-WB-02 | P2 | `test_c2_loop_one_iteration` | event = SimpleNamespace(speakers=[_make_speaker('1')]) | assert list(event_speaker_urls(event)) == ['/event/speaker/1/', '/event/speaker/1/talks.ics'] | L94→L95 (lặp); L94→thoát hàm (thoát vòng lặp) | Pass |
| V2-201-WB-03 | P3 | `test_c2_loop_two_iterations` | event = SimpleNamespace(speakers=[_make_speaker('1'), _make_speaker('2')]) | assert list(event_speaker_urls(event)) == ['/event/speaker/1/', '/event/speaker/1/talks.ics', '/event/speaker… | L94→L95 (lặp); L94→thoát hàm (thoát vòng lặp) | Pass |
