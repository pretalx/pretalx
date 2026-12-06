# Kiểm thử Hộp đen hợp nhất — V2-059 (`render_diff`)

- **File nguồn:** `src/pretalx/common/text/diff.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_059_render_diff.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Độ dài chuỗi so với ngưỡng (với threshold = 10) | Độ dài chuỗi (bước nhảy 1 ký tự) | 15 ký tự | 9, 10, 11 ký tự (mốc threshold = 10) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Giá trị cũ (old_value), Giá trị mới (new_value), Ngưỡng độ dài (threshold), Bật Markdown (markdown), Định dạng nội dung chuỗi.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Giá trị cũ (old_value) | P1: chuỗi khác rỗng | P2: None hoặc chuỗi rỗng ''; P3: kiểu khác chuỗi (int, list) |
| Giá trị mới (new_value) | P1: chuỗi khác rỗng | P2: None hoặc chuỗi rỗng ''; P3: kiểu khác chuỗi (int, list) |
| Ngưỡng độ dài tối thiểu (threshold) | P1: None hoặc 0 (luôn so sánh); P2: số nguyên dương (chỉ so sánh khi có chuỗi dài ≥ threshold) | — |
| Bật hiển thị Markdown (markdown) | P1: True (render Markdown nếu phát hiện); P2: False (không render Markdown) | — |
| Định dạng nội dung chuỗi | P1: văn bản thường; P2: chứa cú pháp Markdown; P3: chứa ký tự HTML | — |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-059-BB-01` | Phân hoạch | old_value: P1; new_value: P1; threshold: P1; markdown: P1; nội dung: P1 | - | render_diff('hello world', 'hello there') | is_diff True; old_html chứa 'hello ' và '<del>world</del>'; new_html chứa '<ins>there</ins>' | Đúng như kết quả mong đợi | **Pass** |
| `V2-059-BB-02` | Phân hoạch | old_value: P1; new_value: P1; threshold: P2; markdown: P1; nội dung: P2 | - | render_diff('line1\nold *x*', 'line1\nnew *x*', threshold=5) | is_diff True (len >= 5); old_html/new_html đã qua render_markdown (có thẻ <p>/<em>) chứa <del>old</del>/<ins>new</ins> | Đúng như kết quả mong đợi | **Pass** |
| `V2-059-BB-03` | Phân hoạch | old_value: P1; new_value: P1; threshold: P1; markdown: P2; nội dung: P3 | - | render_diff('a <b>', 'a <c>', markdown=False) | is_diff True; HTML chứa '&lt;b&gt;' / '&lt;c&gt;', không có thẻ <b> thô | Đúng như kết quả mong đợi | **Pass** |
| `V2-059-BB-04` | Phân hoạch | old_value: P2; new_value: P2 | - | render_diff(None, None) | Trả về {'is_diff': False} | Đúng như kết quả mong đợi | **Pass** |
| `V2-059-BB-05` | Phân hoạch | old_value: P2; new_value: P1; markdown: P1; nội dung: P2 | - | render_diff(None, '**x**') | {'is_diff': False, 'new_html': render_markdown('**x**')} (chứa '<strong>x</strong>'); không có old_html | Đúng như kết quả mong đợi | **Pass** |
| `V2-059-BB-06` | Phân hoạch | old_value: P2; new_value: P1; markdown: P2 | - | render_diff('', '**x**', markdown=False) | Trả về {'is_diff': False} | Đúng như kết quả mong đợi | **Pass** |
| `V2-059-BB-07` | Phân hoạch | old_value: P3; new_value: P3 | - | render_diff(1, 2) | Trả về {'is_diff': False} | Đúng như kết quả mong đợi | **Pass** |
| `V2-059-BB-08` | Biên | Độ dài chuỗi = 10 (= threshold) | - | render_diff('a'*10, 'b'*9, threshold=10) | is_diff True | Đúng như kết quả mong đợi | **Pass** |
| `V2-059-BB-09` | Cận biên | Độ dài chuỗi = 9 (threshold - 1) | - | render_diff('a'*9, 'b'*9, threshold=10) | Trả về {'is_diff': False} | Đúng như kết quả mong đợi | **Pass** |
| `V2-059-BB-10` | Cận biên | Độ dài chuỗi = 11 (threshold + 1) | - | render_diff('a'*11, 'b'*11, threshold=10) | is_diff True | Đúng như kết quả mong đợi | **Pass** |
