# Bộ kiểm thử Hộp đen hợp nhất — V2-356 (`SubmissionSignup.post`)

- **File nguồn:** `src/pretalx/orga/views/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_356_SubmissionSignup_post.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.capacity_form`, `request, *args, **kwargs`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.capacity_form` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: is_valid() == True → lưu form, ghi message thành công, redirect về signup | P2: is_valid() == False → không lưu, gọi self.get(request, *args, **kwargs) | không có biên số – chỉ phân hoạch |
| `request, *args, **kwargs` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối số request + args/kwargs truyền qua self.get(...) khi form không hợp lệ | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-356-BB-01` | Phân hoạch | self.capacity_form: P1 | messages.success được stub; submission.orga_urls.signup = "/orga/ev/submissions/ABC/signup/" | capacity_form.is_valid() -> True, request=req | Gọi form.save(), gọi messages.success(self.request, phrases.base.saved), trả về redirect 302 tới "/orga/ev/submissions/ABC/signup/"; không gọi self.get | Đúng như kết quả mong đợi | **Pass** |
| `V2-356-BB-02` | Phân hoạch | self.capacity_form: P2; request, *args, **kwargs: P1 | messages.success được stub; self.get trả về sentinel response | capacity_form.is_valid() -> False, post(req, "arg1", kw="v1") | Không gọi form.save() hay messages.success; gọi self.get(req, "arg1", kw="v1") và trả về kết quả của nó | Đúng như kết quả mong đợi | **Pass** |
