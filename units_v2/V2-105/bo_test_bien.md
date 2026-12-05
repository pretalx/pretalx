# V2-105 · `get_language_scores` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/management/commands/update_translation_percentages.py` (dòng 14–37)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_105_get_language_scores.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-105-BVA-01 | Biên | `len(LANGUAGES_INFORMATION) = 0` | `pot` có 2 mục; `LANGUAGES_INFORMATION={}` | `get_language_scores()` | Trả về `{}` | Đúng như kết quả mong đợi | Pass |
| V2-105-BVA-02 | Cận biên | `len(LANGUAGES_INFORMATION) = 1` | `pot` có 2 mục; `LANGUAGES_INFORMATION={"en": {}}` | `get_language_scores()` | Trả về `{"en": 100}` | Đúng như kết quả mong đợi | Pass |
| V2-105-BVA-03 | Cận biên | `len(LANGUAGES_INFORMATION) = 2` | `pot` có 2 mục; `LANGUAGES_INFORMATION={"en": {}, "de": {}}`, `de` không có `.mo` | `get_language_scores()` | Trả về `{"en": 100, "de": 0}` | Đúng như kết quả mong đợi | Pass |
| V2-105-BVA-04 | Biên | `translated = 0` (với `total = 2`) | `LANGUAGES_INFORMATION={"de": {}}`, `po.translated_entries()=[]` | `get_language_scores()` | Trả về `{"de": 0}` | Đúng như kết quả mong đợi | Pass |
| V2-105-BVA-05 | Cận biên | `translated = 1` (với `total = 2`) | `LANGUAGES_INFORMATION={"de": {}}`, 1/2 mục khớp `pot_ids` | `get_language_scores()` | Trả về `{"de": 50}` | Đúng như kết quả mong đợi | Pass |
| V2-105-BVA-06 | Biên | `translated = total = 2` | `LANGUAGES_INFORMATION={"de": {}}`, 2/2 mục khớp `pot_ids` | `get_language_scores()` | Trả về `{"de": 100}` | Đúng như kết quả mong đợi | Pass |
