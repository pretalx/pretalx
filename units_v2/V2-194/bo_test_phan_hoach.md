# U255 · `SubmissionCard.draw` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/interfaces/cards.py` (dòng 107–162)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U255_SubmissionCard_draw.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `submission.title (độ dài sau escape)`, `submission.abstract`, `submission.notes`, `sorted_speakers`, `ký tự đặc biệt trong text`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`submission.title (độ dài sau escape)`, `submission.abstract`, `submission.notes`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| submission.title (độ dài sau escape) | P1: len <= 200; P2: len > 200 (cắt còn 199 + '…') | - | len=199, 200, 201 |
| submission.abstract | P1: rỗng/None (bỏ đoạn); P2: len <= 140; P3: len > 140 (cắt) | - | len=139, 140, 141 |
| submission.notes | P1: rỗng/None; P2: len <= 140; P3: len > 140 | - | len=140, 141 |
| sorted_speakers | P1: 0 speaker; P2: >=1 | - | không có biên số – chỉ phân hoạch |
| ký tự đặc biệt trong text | P1: '-' (thêm &hairsp;); P2: '<' '&' (escape) | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U255-BB-01 | title: P1; abstract: P1; notes: P1; sorted_speakers: P2 | submission title='Talk', 1 speaker 'A', abstract='', notes=''; canvas mock | card.draw() | Gọi render_paragraph đúng 3 lần (title, speakers, meta); drawString loại phiên; vẽ QR với url quick_schedule | Đúng như kết quả mong đợi | Pass |
| U255-BB-02 | title: P2; abstract: P2; notes: P2; sorted_speakers: P1 | title='a'*250, abstract='abc', notes='n', không speaker; canvas mock | card.draw() | render_paragraph gọi 5 lần; title = 'a'*199 + '…'; đoạn speakers rỗng ''; abstract 'abc', notes 'n' không cắt | Đúng như kết quả mong đợi | Pass |
| U255-BB-03 | title: P1; abstract: P3; notes: P3; sorted_speakers: P2; ký tự: P1 | title='A-B', abstract='b'*150, notes='n'*150, 1 speaker | card.draw() | render_paragraph gọi 5 lần; title='A-&hairsp;B'; abstract='b'*139+'…'; notes='n'*139+'…' | Đúng như kết quả mong đợi | Pass |
| U255-BB-04 | title: P1; ký tự: P2 | title='A & C<' | card.draw() | Text title = 'A &amp; C&lt;' (đã escape) | Đúng như kết quả mong đợi | Pass |
| U255-BB-05 | title: P1; ký tự: P2 (sát biên) | title='a'*197 + '&b' (199 ký tự gốc, 203 sau escape) | card.draw() | Mong đợi không cắt (gốc < 200); thực tế cắt sau escape thành '...&am…' làm hỏng entity [NGHI LỖI: _text cắt chuỗi sau khi escape, đếm sai độ dài và có thể cắt giữa entity HTML] | XFAIL (NGHI LỖI: _text cắt chuỗi sau khi escape, có thể cắt giữa entity HTML) | XFAIL |
