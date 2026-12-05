# Kiểm thử Hộp đen hợp nhất — V2-352 (`SubmissionSpeakers.post`)

- **File nguồn:** `src/pretalx/orga/views/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_352_SubmissionSpeakers_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.user.has_perm("submission.update_submission", self.object) | P1: True (có quyền cập nhật bài nộp) → gọi super().post(request, *args, **kwargs) | P2: False (không có quyền) → ném Http404 |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-352-BB-01` | Phân hoạch | has_perm: P1 (True) | super().post trả về HttpResponse("ok"); user.has_perm trả về True | view.post(request, "x", code="ABC") | Kiểm tra quyền ("submission.update_submission", self.object), gọi super().post(request, "x", code="ABC") và trả về response | Đúng như kết quả mong đợi | **Pass** |
| `V2-352-BB-02` | Phân hoạch | has_perm: P2 (False) | user.has_perm trả về False | view.post(request) | Ném ngoại lệ Http404; không gọi super().post | Đúng như kết quả mong đợi | **Pass** |
