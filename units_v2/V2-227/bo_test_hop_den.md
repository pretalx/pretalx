# Bộ kiểm thử Hộp đen hợp nhất — V2-227 (`VerifyView.get_success_url`)

- **File nguồn:** `src/pretalx/cfp/views/auth.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_227_VerifyView_get_success_url.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `user so với self.request.user`, `self.request.session["verification_next"]`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `user so với self.request.user` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: self.request.user == user (cùng người dùng đã đăng nhập); P2: self.request.user != user (chưa đăng nhập hoặc người dùng khác) | — | không có biên số – chỉ phân hoạch |
| `self.request.session["verification_next"]` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có giá trị URL truthy; P2: không có hoặc falsy (None/"") | — | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-227-BB-01` | Phân hoạch | user: P1 (==); session["verification_next"]: P1 (có giá trị) | request.user = u1, request.event.slug = "demo", request.session = {"verification_next": "/demo/submit/"} | get_success_url(u1) | Trả về "/demo/submit/" và xóa khóa "verification_next" khỏi session | Đúng như kết quả mong đợi | **Pass** |
| `V2-227-BB-02` | Phân hoạch | user: P1 (==); session["verification_next"]: P2 (vắng mặt) | request.user = u1, request.event.slug = "demo", request.session = {} | get_success_url(u1) | Trả về URL reverse("cfp:event.user.submissions", kwargs={"event": "demo"}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-227-BB-03` | Phân hoạch | user: P2 (!=) | request.user = u1, request.event.slug = "demo", request.session = {"verification_next": "/demo/submit/"} | get_success_url(u2) | Trả về build_login_redirect_url(request.event, target), giữ nguyên "verification_next" trong session | Đúng như kết quả mong đợi | **Pass** |
