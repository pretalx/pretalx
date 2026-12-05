# U255 · `SubmissionCard.draw` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/interfaces/cards.py` (dòng 107–162)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U255_SubmissionCard_draw.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `submission.title (độ dài sau escape)`, `submission.abstract`, `submission.notes`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `sorted_speakers`, `ký tự đặc biệt trong text`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `submission.title (độ dài sau escape)` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | len=199, 200, 201 | Xét biên mạnh (OFAT) |
| `submission.abstract` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | len=139, 140, 141 | Xét biên mạnh (OFAT) |
| `submission.notes` | int / miền có thứ tự (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | len=140, 141 | Xét biên mạnh (OFAT) |
| `sorted_speakers` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `ký tự đặc biệt trong text` | str / độ dài (int) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U255-BB-06 | Biên | title: len=200 (P1) | title='a'*200 | card.draw() | Paragraph title text = 'a'*200 không cắt | Đúng như kết quả mong đợi | Pass |
| U255-BB-07 | Biên | abstract: len=140 (P2) | abstract='b'*140 | card.draw() | Không cắt | Đúng như kết quả mong đợi | Pass |
| U255-BB-08 | Cận biên | title: len=201 (P2) | title='a'*201 | card.draw() | Paragraph title = 'a'*199 + '…' | Đúng như kết quả mong đợi | Pass |
| U255-BB-09 | Cận biên | title: len=199 (P1) | title='a'*199 | card.draw() | Không cắt | Đúng như kết quả mong đợi | Pass |
| U255-BB-10 | Cận biên | abstract: len=141 (P3) / 139 (P2) | abstract='b'*141 (và 'b'*139) | card.draw() | 141 -> 'b'*139+'…'; 139 -> giữ nguyên | Đúng như kết quả mong đợi | Pass |
| U255-BB-11 | Cận biên | notes: len=141 (P3) | notes='n'*141 | card.draw() | 'n'*139+'…' | Đúng như kết quả mong đợi | Pass |
