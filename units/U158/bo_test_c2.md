# U158 · `datetimerange` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/templatetags/datetimerange.py` (dòng 49–74)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U158_datetimerange.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 12`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U158-WB-01 | `START → 1 → 3 → 5 → 7 → EXIT` | L50→L52 (Sai); L52→L54 (Sai); L57→L66 (Sai) |
| P2 | U158-WB-02 | `START → 1 → 3 → 4 → EXIT` | L50→L52 (Sai); L52→L53 (Đúng) |
| P3 | U158-WB-03 | `START → 1 → 2 → EXIT` | L50→L51 (Đúng) |
| P4 | U158-WB-04 | `START → 1 → 3 → 5 → 6 → EXIT` | L50→L52 (Sai); L52→L54 (Sai); L57→L58 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U158-WB-01 | P1 | end=datetime.datetime(2025, 5, 2, 12, 0, tzinfo=datetime.timezone.utc) | assert '<span class="timerange-block">' in result; assert "</time> – <time " in result | L50→L52 (Sai); L52→L54 (Sai); L57→L66 (Sai) | Pass |
| U158-WB-02 | P2 | Kịch bản dựng trong test: renders single time when end missing | assert result.startswith("<time "); assert 'class="timerange-block"' not in result | L50→L52 (Sai); L52→L53 (Đúng) | Pass |
| U158-WB-03 | P3 | Kịch bản dựng trong test: returns empty when both missing | assert datetimerange(None, None) == "" | L50→L51 (Đúng) | Pass |
| U158-WB-04 | P4 | Kịch bản dựng trong test: same day uses en dash without spaces | assert '<span class="timerange-block">' in result; assert "</time>–<time " in result | L50→L52 (Sai); L52→L54 (Sai); L57→L58 (Đúng) | Pass |
