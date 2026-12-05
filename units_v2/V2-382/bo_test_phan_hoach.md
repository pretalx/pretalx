# V2-382 · `delete_review` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/domain/review.py` (dòng 24–29)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_382_delete_review.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``review.answers.all()``, ``person``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``review.answers.all()``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `review.answers.all()` | P1: rỗng `[]`; P2: có ≥ 1 câu trả lời (`Answer`) | | số câu trả lời: 0 (biên dưới), 1 (cận biên), 2 (nhiều phần tử) |
| `person` | P1: `None` (mặc định); P2: đối tượng `User` cụ thể | | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-382-BB-01 | `answers`: P1; `person`: P1 | `transaction.atomic` được stub; `review.answers.all()` trả `[]` | `delete_review(review)` | Không xóa câu trả lời nào; gọi `review.delete(log_kwargs={"person": None, "orga": True})`; trả `None` | Đúng như kết quả mong đợi | Pass |
| V2-382-BB-02 | `answers`: P2; `person`: P2 | `transaction.atomic` được stub; `review.answers.all()` trả `[a1, a2]` | `delete_review(review, person=user)` | Gọi `a1.delete(skip_log=True)`, `a2.delete(skip_log=True)` rồi gọi `review.delete(log_kwargs={"person": user, "orga": True})`; trả `None` | Đúng như kết quả mong đợi | Pass |
