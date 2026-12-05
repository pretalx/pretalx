# V2-212 · `ReviewWriteSerializer.validate_submission` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/serializers/review.py` (dòng 118–123)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_212_ReviewWriteSerializer_validate_submission.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``value` (kết hợp trạng thái `self.event.reviews` và `self.context["request"].user`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `value` (kết hợp trạng thái `self.event.reviews` và `self.context["request"].user`) | P1: bài nộp chưa được `request.user` đánh giá trong `self.event` (`exists() == False`) | P2: bài nộp đã được `request.user` đánh giá trong `self.event` (`exists() == True`) → `ValidationError` | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-212-BB-01 | value: P1 | `self.event.reviews.filter(user=u1, submission=sub1).exists()` trả về `False` | `validate_submission(self_stub, sub1)` | Trả về `sub1` (không lỗi) | Đúng như kết quả mong đợi | Pass |
| V2-212-BB-02 | value: P2 | `self.event.reviews.filter(user=u1, submission=sub1).exists()` trả về `True` | `validate_submission(self_stub, sub1)` | Ném `ValidationError("You have already reviewed this submission.")` | Đúng như kết quả mong đợi | Pass |
