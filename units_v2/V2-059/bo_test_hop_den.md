# Bộ kiểm thử Hộp đen hợp nhất — V2-059 (`render_diff`)

- **File nguồn:** `src/pretalx/common/text/diff.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_059_render_diff.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `threshold` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: len = threshold-1, threshold, threshold+1.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `old_value/new_value`, `markdown`, `nội dung`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `old_value/new_value` | str / độ dài (int) | Norm (mặc định hợp lệ) | P1: cả hai str khác rỗng → diff | P2: một bên None/''; P3: kiểu khác str (int, list) | Không có biên số – chỉ phân hoạch |
| `threshold` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None/0 → luôn diff; P2: >0 → chỉ diff khi len(old) hoặc len(new) >= threshold | - | len = threshold-1, threshold, threshold+1 |
| `markdown` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: True → render markdown nếu phát hiện; P2: False | - | Không có biên số – chỉ phân hoạch |
| `nội dung` | str / độ dài (int) | Norm (mặc định hợp lệ) | P1: văn bản thường; P2: chứa markdown; P3: chứa ký tự HTML | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U017-BB-01` | Phân hoạch | old_value/new_value: P1; threshold: P1; markdown: P1; nội dung: P1 | - | render_diff('hello world', 'hello there') | is_diff True; old_html chứa 'hello ' và '<del>world</del>'; new_html chứa '<ins>there</ins>' | Đúng như kết quả mong đợi | **Pass** |
| `U017-BB-02` | Phân hoạch | old_value/new_value: P1; threshold: P2; markdown: P1; nội dung: P2 | - | render_diff('line1\nold *x*', 'line1\nnew *x*', threshold=5) | is_diff True (len >= 5); old_html/new_html đã qua render_markdown (có thẻ <p>/<em>) chứa <del>old</del>/<ins>new</ins> | Đúng như kết quả mong đợi | **Pass** |
| `U017-BB-03` | Phân hoạch | old_value/new_value: P1; threshold: P1; markdown: P2; nội dung: P3 | - | render_diff('a <b>', 'a <c>', markdown=False) | is_diff True; HTML chứa '&lt;b&gt;' / '&lt;c&gt;', không có thẻ <b> thô | Đúng như kết quả mong đợi | **Pass** |
| `U017-BB-04` | Phân hoạch | old_value/new_value: P2 (None/None) | - | render_diff(None, None) | Trả về {'is_diff': False} | Đúng như kết quả mong đợi | **Pass** |
| `U017-BB-05` | Phân hoạch | old_value/new_value: P2 (một bên None, markdown) | - | render_diff(None, '**x**') | {'is_diff': False, 'new_html': render_markdown('**x**')} (chứa '<strong>x</strong>'); không có old_html | Đúng như kết quả mong đợi | **Pass** |
| `U017-BB-06` | Phân hoạch | old_value/new_value: P2 (một bên '', markdown=False) | - | render_diff('', '**x**', markdown=False) | Trả về {'is_diff': False} | Đúng như kết quả mong đợi | **Pass** |
| `U017-BB-07` | Phân hoạch | old_value/new_value: P3 | - | render_diff(1, 2) | Trả về {'is_diff': False} | Đúng như kết quả mong đợi | **Pass** |
| `U017-BB-08` | Biên | threshold: len = threshold (P2) | - | render_diff('a'*10, 'b'*9, threshold=10) | is_diff True | Đúng như kết quả mong đợi | **Pass** |
| `U017-BB-09` | Cận biên | threshold: len = threshold-1 | - | render_diff('a'*9, 'b'*9, threshold=10) | Trả về {'is_diff': False} | Đúng như kết quả mong đợi | **Pass** |
| `U017-BB-10` | Cận biên | threshold: len = threshold+1 | - | render_diff('a'*11, 'b'*11, threshold=10) | is_diff True | Đúng như kết quả mong đợi | **Pass** |
