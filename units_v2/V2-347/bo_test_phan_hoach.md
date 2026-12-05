# V2-347 · `ReviewSubmissionDelete.action_object_name` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/review.py` (dòng 756–759)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_347_ReviewSubmissionDelete_action_object_name.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.object``, `Quan hệ `self.object.user` vs `self.request.user``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.object` | P1: đối tượng Review tồn tại (truthy); P2: `None` → trả về `"Your review"` | Không có | không có biên số – chỉ phân hoạch |
| Quan hệ `self.object.user` vs `self.request.user` | P1: `self.object.user != self.request.user` → `"{name}'s review"`; P2: `self.object.user == self.request.user` → `"Your review"` | Không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-347-BB-01 | `object`: P1; `user`: P1 (`!=`) | `review_user` có `get_display_name() -> "Alice"`, `request_user` là user khác | `self.object = Review(user=review_user)`, `self.request.user = request_user` | `"Alice's review"` | Đúng như kết quả mong đợi | Pass |
| V2-347-BB-02 | `object`: P1; `user`: P2 (`==`) | `same_user` dùng cho cả `self.object.user` và `self.request.user` | `self.object = Review(user=same_user)`, `self.request.user = same_user` | `"Your review"` | Đúng như kết quả mong đợi | Pass |
| V2-347-BB-03 | `object`: P2 (`None`) | `self.object = None` | `self.object = None`, `self.request.user = user` | `"Your review"` | Đúng như kết quả mong đợi | Pass |
