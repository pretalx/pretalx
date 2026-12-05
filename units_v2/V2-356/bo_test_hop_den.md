# Kiểm thử Hộp đen hợp nhất — V2-356 (`SubmissionSignup.post`)

- **File nguồn:** `src/pretalx/orga/views/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_356_SubmissionSignup_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.capacity_form | P1: is_valid() == True → lưu form, ghi message thành công, redirect về signup | P2: is_valid() == False → không lưu, gọi self.get(request, *args, **kwargs) |
| Request, *args, **tham số bổ sung | P1: đối số request + args/kwargs truyền qua self.get(...) khi form không hợp lệ | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-356-BB-01` | Phân hoạch | self.capacity_form: P1 | messages.success được stub; submission.orga_urls.signup = "/orga/ev/submissions/ABC/signup/" | capacity_form.is_valid() -> True, request=req | Gọi form.save(), gọi messages.success(self.request, phrases.base.saved), trả về redirect 302 tới "/orga/ev/submissions/ABC/signup/"; không gọi self.get | Đúng như kết quả mong đợi | **Pass** |
| `V2-356-BB-02` | Phân hoạch | self.capacity_form: P2; request, *args, **kwargs: P1 | messages.success được stub; self.get trả về sentinel response | capacity_form.is_valid() -> False, post(req, "arg1", kw="v1") | Không gọi form.save() hay messages.success; gọi self.get(req, "arg1", kw="v1") và trả về kết quả của nó | Đúng như kết quả mong đợi | **Pass** |
