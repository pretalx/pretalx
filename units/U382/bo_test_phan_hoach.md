# U382 · `SpeakerProfileForm.clean_locale` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/interfaces/forms/profile.py` (dòng 155–156)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U382_SpeakerProfileForm_clean_locale.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| cleaned_data['locale'] | P1: mã locale 'de'; P2: '' hoặc thiếu → None | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U382-BB-01 | cleaned_data['locale']: P1 | cleaned_data={'locale':'de'} | clean_locale() | Trả 'de' | Đúng như kết quả mong đợi | Pass |
| U382-BB-02 | cleaned_data['locale']: P2 | cleaned_data={'locale':''} | clean_locale() | Trả None | Đúng như kết quả mong đợi | Pass |
| U382-BB-03 | cleaned_data['locale']: P2 | cleaned_data={} (thiếu khóa locale) | clean_locale() | Trả None | Đúng như kết quả mong đợi | Pass |
