# U237 · `detect_markdown` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/text/diff.py` (dòng 32–36)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U237_detect_markdown.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| text | P1: str chứa dấu hiệu markdown (*, _, link, #-######+khoảng trắng, ```, list, số., >, xuống dòng) → True; P2: str thường → False | P3: None/''/không phải str → False | số '#' đầu dòng: 6 (True), 7 (False) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U237-BB-01 | text: P1 (nhấn mạnh/link) | - | text='a *b*'; text='[x](http://y)'; text='snake_case' | Trả về True cho cả ba | Đúng như kết quả mong đợi | Pass |
| U237-BB-02 | text: P1 (xuống dòng/list/quote) | - | text='a\nb'; text='- item'; text='1. item'; text='> q' | Trả về True | Đúng như kết quả mong đợi | Pass |
| U237-BB-03 | text: P2 | - | text='plain text' | Trả về False | Đúng như kết quả mong đợi | Pass |
| U237-BB-04 | text: P2 (# không khoảng trắng) | - | text='#hashtag' | Trả về False | Đúng như kết quả mong đợi | Pass |
| U237-BB-05 | text: P3 | - | text=None; text=''; text=5 | Trả về False cho cả ba | Đúng như kết quả mong đợi | Pass |
