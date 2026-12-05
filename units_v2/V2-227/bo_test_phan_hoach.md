# V2-227 · `VerifyView.get_success_url` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/views/auth.py` (dòng 45–51)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_227_VerifyView_get_success_url.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``user` so với `self.request.user``, ``self.request.session["verification_next"]``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `user` so với `self.request.user` | P1: `self.request.user == user` (cùng người dùng đã đăng nhập); P2: `self.request.user != user` (chưa đăng nhập hoặc người dùng khác) | — | không có biên số – chỉ phân hoạch |
| `self.request.session["verification_next"]` | P1: có giá trị URL truthy; P2: không có hoặc falsy (`None`/`""`) | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-227-BB-01 | `user`: P1 (`==`); `session["verification_next"]`: P1 (có giá trị) | `request.user = u1`, `request.event.slug = "demo"`, `request.session = {"verification_next": "/demo/submit/"}` | `get_success_url(u1)` | Trả về `"/demo/submit/"` và xóa khóa `"verification_next"` khỏi `session` | Đúng như kết quả mong đợi | Pass |
| V2-227-BB-02 | `user`: P1 (`==`); `session["verification_next"]`: P2 (vắng mặt) | `request.user = u1`, `request.event.slug = "demo"`, `request.session = {}` | `get_success_url(u1)` | Trả về URL `reverse("cfp:event.user.submissions", kwargs={"event": "demo"})` | Đúng như kết quả mong đợi | Pass |
| V2-227-BB-03 | `user`: P2 (`!=`) | `request.user = u1`, `request.event.slug = "demo"`, `request.session = {"verification_next": "/demo/submit/"}` | `get_success_url(u2)` | Trả về `build_login_redirect_url(request.event, target)`, giữ nguyên `"verification_next"` trong `session` | Đúng như kết quả mong đợi | Pass |
