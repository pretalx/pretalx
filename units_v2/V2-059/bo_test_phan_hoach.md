# U017 · `render_diff` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/text/diff.py` (dòng 88–155)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U017_render_diff.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `threshold`, `old_value/new_value`, `markdown`, `nội dung`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`threshold`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| old_value/new_value | P1: cả hai str khác rỗng → diff | P2: một bên None/''; P3: kiểu khác str (int, list) | không có biên số – chỉ phân hoạch |
| threshold | P1: None/0 → luôn diff; P2: >0 → chỉ diff khi len(old) hoặc len(new) >= threshold | - | len = threshold-1, threshold, threshold+1 |
| markdown | P1: True → render markdown nếu phát hiện; P2: False | - | không có biên số – chỉ phân hoạch |
| nội dung | P1: văn bản thường; P2: chứa markdown; P3: chứa ký tự HTML | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U017-BB-01 | old_value/new_value: P1; threshold: P1; markdown: P1; nội dung: P1 | - | render_diff('hello world', 'hello there') | is_diff True; old_html chứa 'hello ' và '<del>world</del>'; new_html chứa '<ins>there</ins>' | Đúng như kết quả mong đợi | Pass |
| U017-BB-02 | old_value/new_value: P1; threshold: P2; markdown: P1; nội dung: P2 | - | render_diff('line1\nold *x*', 'line1\nnew *x*', threshold=5) | is_diff True (len >= 5); old_html/new_html đã qua render_markdown (có thẻ <p>/<em>) chứa <del>old</del>/<ins>new</ins> | Đúng như kết quả mong đợi | Pass |
| U017-BB-03 | old_value/new_value: P1; threshold: P1; markdown: P2; nội dung: P3 | - | render_diff('a <b>', 'a <c>', markdown=False) | is_diff True; HTML chứa '&lt;b&gt;' / '&lt;c&gt;', không có thẻ <b> thô | Đúng như kết quả mong đợi | Pass |
| U017-BB-04 | old_value/new_value: P2 (None/None) | - | render_diff(None, None) | Trả về {'is_diff': False} | Đúng như kết quả mong đợi | Pass |
| U017-BB-05 | old_value/new_value: P2 (một bên None, markdown) | - | render_diff(None, '**x**') | {'is_diff': False, 'new_html': render_markdown('**x**')} (chứa '<strong>x</strong>'); không có old_html | Đúng như kết quả mong đợi | Pass |
| U017-BB-06 | old_value/new_value: P2 (một bên '', markdown=False) | - | render_diff('', '**x**', markdown=False) | Trả về {'is_diff': False} | Đúng như kết quả mong đợi | Pass |
| U017-BB-07 | old_value/new_value: P3 | - | render_diff(1, 2) | Trả về {'is_diff': False} | Đúng như kết quả mong đợi | Pass |
