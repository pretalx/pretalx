# Bộ kiểm thử Hộp đen hợp nhất — V2-194 (`SubmissionCard.draw`)

- **File nguồn:** `src/pretalx/submission/interfaces/cards.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_194_SubmissionCard_draw.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `submission.title (độ dài sau escape)` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: len=199, 200, 201.
  - `submission.abstract` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: len=139, 140, 141.
  - `submission.notes` — Kiểu/bước: `int / miền có thứ tự (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: len=140, 141.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `sorted_speakers`, `ký tự đặc biệt trong text`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `submission.title (độ dài sau escape)` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: len <= 200; P2: len > 200 (cắt còn 199 + '…') | - | len=199, 200, 201 |
| `submission.abstract` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng/None (bỏ đoạn); P2: len <= 140; P3: len > 140 (cắt) | - | len=139, 140, 141 |
| `submission.notes` | int / miền có thứ tự (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng/None; P2: len <= 140; P3: len > 140 | - | len=140, 141 |
| `sorted_speakers` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: 0 speaker; P2: >=1 | - | Không có biên số – chỉ phân hoạch |
| `ký tự đặc biệt trong text` | str / độ dài (int) | Norm (mặc định hợp lệ) | P1: '-' (thêm &hairsp;); P2: '<' '&' (escape) | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U255-BB-01` | Phân hoạch | title: P1; abstract: P1; notes: P1; sorted_speakers: P2 | submission title='Talk', 1 speaker 'A', abstract='', notes=''; canvas mock | card.draw() | Gọi render_paragraph đúng 3 lần (title, speakers, meta); drawString loại phiên; vẽ QR với url quick_schedule | Đúng như kết quả mong đợi | **Pass** |
| `U255-BB-02` | Phân hoạch | title: P2; abstract: P2; notes: P2; sorted_speakers: P1 | title='a'*250, abstract='abc', notes='n', không speaker; canvas mock | card.draw() | render_paragraph gọi 5 lần; title = 'a'*199 + '…'; đoạn speakers rỗng ''; abstract 'abc', notes 'n' không cắt | Đúng như kết quả mong đợi | **Pass** |
| `U255-BB-03` | Phân hoạch | title: P1; abstract: P3; notes: P3; sorted_speakers: P2; ký tự: P1 | title='A-B', abstract='b'*150, notes='n'*150, 1 speaker | card.draw() | render_paragraph gọi 5 lần; title='A-&hairsp;B'; abstract='b'*139+'…'; notes='n'*139+'…' | Đúng như kết quả mong đợi | **Pass** |
| `U255-BB-04` | Phân hoạch | title: P1; ký tự: P2 | title='A & C<' | card.draw() | Text title = 'A &amp; C&lt;' (đã escape) | Đúng như kết quả mong đợi | **Pass** |
| `U255-BB-05` | Phân hoạch | title: P1; ký tự: P2 (sát biên) | title='a'*197 + '&b' (199 ký tự gốc, 203 sau escape) | card.draw() | Mong đợi không cắt (gốc < 200); thực tế cắt sau escape thành '...&am…' làm hỏng entity [NGHI LỖI: _text cắt chuỗi sau khi escape, đếm sai độ dài và có thể cắt giữa entity HTML] | XFAIL (NGHI LỖI: _text cắt chuỗi sau khi escape, có thể cắt giữa entity HTML) | **XFAIL** |
| `U255-BB-06` | Biên | title: len=200 (P1) | title='a'*200 | card.draw() | Paragraph title text = 'a'*200 không cắt | Đúng như kết quả mong đợi | **Pass** |
| `U255-BB-07` | Biên | abstract: len=140 (P2) | abstract='b'*140 | card.draw() | Không cắt | Đúng như kết quả mong đợi | **Pass** |
| `U255-BB-08` | Cận biên | title: len=201 (P2) | title='a'*201 | card.draw() | Paragraph title = 'a'*199 + '…' | Đúng như kết quả mong đợi | **Pass** |
| `U255-BB-09` | Cận biên | title: len=199 (P1) | title='a'*199 | card.draw() | Không cắt | Đúng như kết quả mong đợi | **Pass** |
| `U255-BB-10` | Cận biên | abstract: len=141 (P3) / 139 (P2) | abstract='b'*141 (và 'b'*139) | card.draw() | 141 -> 'b'*139+'…'; 139 -> giữ nguyên | Đúng như kết quả mong đợi | **Pass** |
| `U255-BB-11` | Cận biên | notes: len=141 (P3) | notes='n'*141 | card.draw() | 'n'*139+'…' | Đúng như kết quả mong đợi | **Pass** |
