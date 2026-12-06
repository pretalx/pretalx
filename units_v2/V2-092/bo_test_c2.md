# V2-092 · `merged_speaker_availabilities` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/domain/availability.py` (dòng 24–53)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_092_merged_speaker_availabilities.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 13`, `E = 16`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-092-WB-01 | `START → 1 → 2 → 3 → 2 → 4 → 5 → 6 → 7 → 5 → 11 → EXIT ; START → 1 → 2 → 4 → 5 → 6 → 8 → 9 → 5 → 11 → EXIT ; START → 1 → 2 → 4 → 5 → 6 → 8 → 10 → 5 → 11 → EXIT` | L32→L33 (lặp); L32→L35 (thoát vòng lặp); L41→L42 (lặp); L41→L53 (thoát vòng lặp); L47→L48 (Đúng); L47→L49 (Sai); L49→L50 (Đúng); L49→L52 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-092-WB-01 | P1 | `test_merged_speaker_availabilities_handles_zero_one_and_multiple_speakers` | a1 = SimpleNamespace(person_id=1, name='a1'); a2 = SimpleNamespace(person_id=2, name='a2'); a3 = SimpleNamespace(person_id=2, name='a3') (+7 thiết lập) | assert result == {10: [], 11: ['union', a1], 12: ['intersection', [a1], [a2, a3]]} | L32→L33 (lặp); L32→L35 (thoát vòng lặp); L41→L42 (lặp); L41→L53 (thoát vòng lặp); L47→L48 (Đúng); L47→L49 (Sai); L49→L50 (Đúng); L49→L52 (Sai) | Pass |
