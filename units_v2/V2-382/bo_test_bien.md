# V2-382 · `delete_review` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/domain/review.py` (dòng 24–29)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_382_delete_review.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``review.answers.all()``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``person``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``review.answers.all()`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số câu trả lời: 0 (biên dưới), 1 (cận biên), 2 (nhiều phần tử) | Xét biên mạnh (OFAT) |
| ``person`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-382-BB-03 | Biên | `len(review.answers.all()) = 0` (biên dưới vòng lặp) | `transaction.atomic` được stub | `answers=[]` | 0 lần gọi `answer.delete`, 1 lần gọi `review.delete` | Đúng như kết quả mong đợi | Pass |
| V2-382-BB-04 | Cận biên | `len(review.answers.all()) = 1` (min + 1) | `transaction.atomic` được stub | `answers=[a1]` | 1 lần gọi `a1.delete(skip_log=True)`, sau đó gọi `review.delete` | Đúng như kết quả mong đợi | Pass |
| V2-382-BB-05 | Cận biên | `len(review.answers.all()) = 2` (min + 2) | `transaction.atomic` được stub | `answers=[a1, a2]` | 2 lần gọi `delete(skip_log=True)` cho `a1`, `a2`, sau đó gọi `review.delete` | Đúng như kết quả mong đợi | Pass |
