# U341 · `render_markdown_plaintext` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/templatetags/rich_text.py` (dòng 377–382)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U341_render_markdown_plaintext.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| text | P1: chuỗi markdown khác rỗng; P2: kiểu khác str (int) → str() | P3: None/'' → '' | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U341-BB-01 | text: P1 | - | text='**bold** text' | Trả về 'bold text' | Đúng như kết quả mong đợi | Pass |
| U341-BB-02 | text: P1 (HTML nguy hiểm) | - | text='<script>alert(1)</script>hi' | Kết quả không chứa '<script>'/thẻ HTML nào; chứa 'hi' | Đúng như kết quả mong đợi | Pass |
| U341-BB-03 | text: P1 (tiêu đề + khoảng trắng) | - | text='  # Title\n\npara  ' | Kết quả '# Title\n\npara': không có khoảng trắng đầu/cuối, chứa 'Title' và 'para'; '#' vẫn còn vì có 2 khoảng trắng trước '#' nên Markdown không coi là tiêu đề | Đúng như kết quả mong đợi | Pass |
| U341-BB-04 | text: P2 | - | text=42 | Trả về '42' | Đúng như kết quả mong đợi | Pass |
| U341-BB-05 | text: P3 | - | text=None; text='' | Trả về '' cho cả hai | Đúng như kết quả mong đợi | Pass |
