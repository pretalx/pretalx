# V2-108 · `datetimerange` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/templatetags/datetimerange.py` (dòng 49–74)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_108_datetimerange.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 12`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **6 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-108-WB-01 | `START → 1 → 2 → EXIT` | L50→L51 (Đúng) |
| P2 | V2-108-WB-02 | `START → 1 → 3 → 4 → EXIT` | L50→L52 (Sai); L52→L53 (Đúng) |
| P3 | V2-108-WB-03 | `START → 1 → 3 → 5 → 6 → 8 → EXIT` | L50→L52 (Sai); L52→L54 (Sai); L57→L58 (Đúng) |
| P4 | V2-108-WB-04 | `START → 1 → 3 → 5 → 7 → 8 → EXIT` | L50→L52 (Sai); L52→L54 (Sai); L57→L66 (Sai) |
| P5 | V2-108-WB-05 | `START → 1 → 3 → 5 → 7 → 8 → EXIT` | L50→L52 (Sai); L52→L54 (Sai); L57→L66 (Sai) |
| P6 | V2-108-WB-06 | `START → 1 → 3 → 5 → 7 → 8 → EXIT` | L50→L52 (Sai); L52→L54 (Sai); L57→L66 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-108-WB-01 | P1 | `test_datetimerange_returns_empty_when_both_missing` | Gọi `test_datetimerange_returns_empty_when_both_missing` | assert datetimerange(None, None) == '' | L50→L51 (Đúng) | Pass |
| V2-108-WB-02 | P2 | `test_datetimerange_renders_single_time_when_end_missing` | start = datetime(2025, 5, 1, 10, 0, tzinfo=UTC); result = datetimerange(start, None) | assert result.startswith('<time '); assert 'class="timerange-block"' not in result | L50→L52 (Sai); L52→L53 (Đúng) | Pass |
| V2-108-WB-03 | P3 | `test_datetimerange_same_day_uses_en_dash_without_spaces` | start = datetime(2025, 5, 1, 10, 0, tzinfo=UTC); end = datetime(2025, 5, 1, 12, 30, tzinfo=UTC); result = datetimerange(start, end) | assert '<span class="timerange-block">' in result; assert '</time>–<time ' in result | L50→L52 (Sai); L52→L54 (Sai); L57→L58 (Đúng) | Pass |
| V2-108-WB-04 | P4 | `test_datetimerange_different_day_uses_spaced_en_dash[end0]` | Tham số (end) = datetime(2025, 5, 2, 12, 0, tzinfo=UTC); start = datetime(2025, 5, 1, 10, 0, tzinfo=UTC); result = datetimerange(start, end) | assert '<span class="timerange-block">' in result; assert '</time> – <time ' in result | L50→L52 (Sai); L52→L54 (Sai); L57→L66 (Sai) | Pass |
| V2-108-WB-05 | P5 | `test_datetimerange_different_day_uses_spaced_en_dash[end1]` | Tham số (end) = datetime(2025, 6, 1, 12, 0, tzinfo=UTC); start = datetime(2025, 5, 1, 10, 0, tzinfo=UTC); result = datetimerange(start, end) | assert '<span class="timerange-block">' in result; assert '</time> – <time ' in result | L50→L52 (Sai); L52→L54 (Sai); L57→L66 (Sai) | Pass |
| V2-108-WB-06 | P6 | `test_datetimerange_different_day_uses_spaced_en_dash[end2]` | Tham số (end) = datetime(2026, 5, 1, 12, 0, tzinfo=UTC); start = datetime(2025, 5, 1, 10, 0, tzinfo=UTC); result = datetimerange(start, end) | assert '<span class="timerange-block">' in result; assert '</time> – <time ' in result | L50→L52 (Sai); L52→L54 (Sai); L57→L66 (Sai) | Pass |
