# V2-391 · `Submission.get_content_locale_display` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 487–491)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_391_Submission_get_content_locale_display.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.content_locale` | P1: thuộc `event.named_content_locales`; P2: không thuộc `named_content_locales` nhưng thuộc `event.available_content_locales`; P3: không thuộc cả hai danh sách | | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-391-BB-01 | `content_locale`: P1 | `named_content_locales=[("en", "English")]`, `available_content_locales=[("en", "English"), ("vi", "Vietnamese")]` | `content_locale="en"` | `"English"` | Đúng như kết quả mong đợi | Pass |
| V2-391-BB-02 | `content_locale`: P2 | `named_content_locales=[("en", "English")]`, `available_content_locales=[("en", "English"), ("vi", "Vietnamese")]` | `content_locale="vi"` | `"Vietnamese"` | Đúng như kết quả mong đợi | Pass |
| V2-391-BB-03 | `content_locale`: P3 | `named_content_locales=[("en", "English")]`, `available_content_locales=[("en", "English")]` | `content_locale="xx"` | `"xx"` (fallback về chính mã ngôn ngữ) | Đúng như kết quả mong đợi | Pass |
