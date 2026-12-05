# V2-356 · `SubmissionSignup.post` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 969–975)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_356_SubmissionSignup_post.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.capacity_form``, ``request`, `*args`, `**kwargs``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.capacity_form` | P1: `is_valid() == True` → lưu form, ghi message thành công, redirect về `signup` | P2: `is_valid() == False` → không lưu, gọi `self.get(request, *args, **kwargs)` | không có biên số – chỉ phân hoạch |
| `request`, `*args`, `**kwargs` | P1: đối số request + args/kwargs truyền qua `self.get(...)` khi form không hợp lệ | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-356-BB-01 | `self.capacity_form`: P1 | `messages.success` được stub; `submission.orga_urls.signup = "/orga/ev/submissions/ABC/signup/"` | `capacity_form.is_valid() -> True`, `request=req` | Gọi `form.save()`, gọi `messages.success(self.request, phrases.base.saved)`, trả về redirect 302 tới `"/orga/ev/submissions/ABC/signup/"`; không gọi `self.get` | Đúng như kết quả mong đợi | Pass |
| V2-356-BB-02 | `self.capacity_form`: P2; `request`, `*args`, `**kwargs`: P1 | `messages.success` được stub; `self.get` trả về sentinel response | `capacity_form.is_valid() -> False`, `post(req, "arg1", kw="v1")` | Không gọi `form.save()` hay `messages.success`; gọi `self.get(req, "arg1", kw="v1")` và trả về kết quả của nó | Đúng như kết quả mong đợi | Pass |
