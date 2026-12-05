# U111 · `SubmissionInfoForm._prefill_initial` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/interfaces/forms/submission.py` (dòng 78–94)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U111_SubmissionInfoForm__prefill_initial.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| instance | P1: None; P2: có, có submission_type; P3: có, không có submission_type | - | không có biên số – chỉ phân hoạch |
| self.access_code | P1: None; P2: có, gắn submission_types; P3: có, không gắn type/track | - | không có biên số – chỉ phân hoạch |
| initial['submission_type'] có sẵn | P1: có; P2: không | - | không có biên số – chỉ phân hoạch |
| instance.content_locale | P1: có; P2: rỗng | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U111-BB-01 | instance: P1; self.access_code: P1; initial submission_type: P2 | event cfp.default_type=ST0, locale='en' | initial={}, instance=None | initial={'submission_type':ST0,'content_locale':'en'}; không có key 'track' | Đúng như kết quả mong đợi | Pass |
| U111-BB-02 | instance: P1; self.access_code: P2; initial submission_type: P1 | AC.submission_types={ST3}, AC.tracks={T1} | initial={'submission_type':ST5}, instance=None | submission_type=ST3; track=T1; content_locale=event.locale | Đúng như kết quả mong đợi | Pass |
| U111-BB-03 | instance: P2; self.access_code: P1; content_locale: P1 | instance có type ST1, content_locale='de' | initial={} | initial không đổi ({}) | Đúng như kết quả mong đợi | Pass |
| U111-BB-04 | instance: P3; self.access_code: P2; content_locale: P2 | instance không type, content_locale='' | initial={}, access_code=AC(type ST3) | submission_type=ST3; content_locale=event.locale; không set track (instance có) [NGHI LỖI: instance chưa có submission_type thì truy cập FK ném RelatedObjectDoesNotExist thay vì lấy type từ access code] | XFAIL (NGHI LỖI: instance chưa có submission_type -> truy cập FK không null ném RelatedObjectDoesNotExist thay vì lấy type từ access code) | XFAIL |
| U111-BB-05 | instance: P1; self.access_code: P3; initial submission_type: P2 | AC không type/track | initial={}, instance=None | submission_type=default_type; track=None | Đúng như kết quả mong đợi | Pass |
