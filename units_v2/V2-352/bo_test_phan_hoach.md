# V2-352 · `SubmissionSpeakers.post` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 475–478)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_352_SubmissionSpeakers_post.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``request.user.has_perm("submission.update_submission", self.object)``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `request.user.has_perm("submission.update_submission", self.object)` | P1: `True` (có quyền cập nhật bài nộp) → gọi `super().post(request, *args, **kwargs)` | P2: `False` (không có quyền) → ném `Http404` | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-352-BB-01 | `has_perm`: P1 (`True`) | `super().post` trả về `HttpResponse("ok")`; `user.has_perm` trả về `True` | `view.post(request, "x", code="ABC")` | Kiểm tra quyền `("submission.update_submission", self.object)`, gọi `super().post(request, "x", code="ABC")` và trả về response | Đúng như kết quả mong đợi | Pass |
| V2-352-BB-02 | `has_perm`: P2 (`False`) | `user.has_perm` trả về `False` | `view.post(request)` | Ném ngoại lệ `Http404`; không gọi `super().post` | Đúng như kết quả mong đợi | Pass |
