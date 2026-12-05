# U150 · `PretalxCeleryExceptionReporter.get_extra_intro` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/exceptions.py` (dòng 89–99)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U150_PretalxCeleryExceptionReporter_get_extra_intro.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 13`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U150-WB-01 | `START → 1 → 2 → 4 → 6 → 8 → EXIT` | L91→L92 (Đúng); L93→L95 (Sai); L95→L97 (Sai); L97→L99 (Sai) |
| P2 | U150-WB-02 | `START → 1 → 2 → 3 → 4 → 5 → 6 → 7 → EXIT` | L91→L92 (Đúng); L93→L94 (Đúng); L95→L96 (Đúng); L97→L98 (Đúng) |
| P3 | U150-WB-03 | `START → 1 → 8 → EXIT` | L91→L99 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U150-WB-01 | P1 | celery_args=([], {}) | expected='' ¦ assert reporter.get_extra_intro() == expected | L91→L92 (Đúng); L93→L95 (Sai); L95→L97 (Sai); L97→L99 (Sai) | Pass |
| U150-WB-02 | P2 | celery_args=(['a', 'b'], {'k': 'v'}) | expected="\nTask args: a, b\nTask kwargs: {'k': 'v'}" ¦ assert reporter.get_extra_intro() == expected | L91→L92 (Đúng); L93→L94 (Đúng); L95→L96 (Đúng); L97→L98 (Đúng) | Pass |
| U150-WB-03 | P3 | celery_args=None | expected='' ¦ assert reporter.get_extra_intro() == expected | L91→L99 (Sai) | Pass |
