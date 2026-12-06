# V2-105 · `get_language_scores` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/management/commands/update_translation_percentages.py` (dòng 14–37)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_105_get_language_scores.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 12`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-105-WB-01 | `START → 1 → 2 → 8 → EXIT` | L21→L37 (thoát vòng lặp) |
| P2 | V2-105-WB-02 | `START → 1 → 2 → 3 → 4 → 2 → 8 → EXIT ; START → 1 → 2 → 3 → 5 → 6 → 2 → 8 → EXIT ; START → 1 → 2 → 3 → 5 → 7 → 2 → 8 → EXIT` | L21→L22 (lặp); L21→L37 (thoát vòng lặp); L22→L23 (Đúng); L22→L25 (Sai); L27→L28 (Đúng); L27→L30 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-105-WB-01 | P1 | `test_c2_zero_languages_loop_exit` | settings.LOCALE_PATHS = [Path('/fake/locale')]; settings.LANGUAGES_INFORMATION = {} | assert mod.get_language_scores() == {} | L21→L37 (thoát vòng lặp) | Pass |
| V2-105-WB-02 | P2 | `test_c2_all_branches_en_missing_mo_and_valid_po` | settings.LOCALE_PATHS = [Path('/fake/locale')]; settings.LANGUAGES_INFORMATION = {'en': {}, 'de': {}, 'fr': {}}; mo_fr = str(Path('/fake/locale/fr/LC_MESSAGES/django.mo')) (+2 thiết lập) | assert scores == {'en': 100, 'de': 0, 'fr': 67} | L21→L22 (lặp); L21→L37 (thoát vòng lặp); L22→L23 (Đúng); L22→L25 (Sai); L27→L28 (Đúng); L27→L30 (Sai) | Pass |
