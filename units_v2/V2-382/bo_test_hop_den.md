# Bộ kiểm thử Hộp đen hợp nhất — V2-382 (`delete_review`)

- **File nguồn:** `src/pretalx/submission/domain/review.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_382_delete_review.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `review.answers.all()` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số câu trả lời: 0 (biên dưới), 1 (cận biên), 2 (nhiều phần tử).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `person`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `review.answers.all()` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng []; P2: có >= 1 câu trả lời (Answer) | - | số câu trả lời: 0 (biên dưới), 1 (cận biên), 2 (nhiều phần tử) |
| `person` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: None (mặc định); P2: đối tượng User cụ thể | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-382-BB-01` | Phân hoạch | answers: P1; person: P1 | transaction.atomic được stub; review.answers.all() trả [] | delete_review(review) | Không xóa câu trả lời nào; gọi review.delete(log_kwargs={"person": None, "orga": True}); trả None | Đúng như kết quả mong đợi | **Pass** |
| `V2-382-BB-02` | Phân hoạch | answers: P2; person: P2 | transaction.atomic được stub; review.answers.all() trả [a1, a2] | delete_review(review, person=user) | Gọi a1.delete(skip_log=True), a2.delete(skip_log=True) rồi gọi review.delete(log_kwargs={"person": user, "orga": True}); trả None | Đúng như kết quả mong đợi | **Pass** |
| `V2-382-BB-03` | Biên | len(review.answers.all()) = 0 (biên dưới vòng lặp) | transaction.atomic được stub | answers=[] | 0 lần gọi answer.delete, 1 lần gọi review.delete | Đúng như kết quả mong đợi | **Pass** |
| `V2-382-BB-04` | Cận biên | len(review.answers.all()) = 1 (min + 1) | transaction.atomic được stub | answers=[a1] | 1 lần gọi a1.delete(skip_log=True), sau đó gọi review.delete | Đúng như kết quả mong đợi | **Pass** |
| `V2-382-BB-05` | Cận biên | len(review.answers.all()) = 2 (min + 2) | transaction.atomic được stub | answers=[a1, a2] | 2 lần gọi delete(skip_log=True) cho a1, a2, sau đó gọi review.delete | Đúng như kết quả mong đợi | **Pass** |
