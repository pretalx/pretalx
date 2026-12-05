# Kiểm thử Hộp đen hợp nhất — V2-322 (`AdminUserView.get_context_data`)

- **File nguồn:** `src/pretalx/orga/views/admin.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_322_AdminUserView_get_context_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.action | P1: 'detail' → bổ sung đầy đủ thông tin chi tiết user (pending_email_expired, teams, submissions, tablist, history_with_objects, history_show_event); P2: khác 'detail' (ví dụ 'list', 'update', None) → chỉ trả về context lớp cha | không có phân hoạch không hợp lệ |
| **tham số bổ sung | P1: không có hoặc có tham số bổ sung truyền qua super().get_context_data(**kwargs) | không có phân hoạch không hợp lệ |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-322-BB-01` | Phân hoạch | self.action: P1; **kwargs: P1 | self.action = 'detail'; self.object = user; self.history_tablist = {'history': 'History'}; stub super().get_context_data, pending_email_expired, Submission.objects | view.get_context_data(extra=1) | Dict chứa extra=1, pending_email_expired, teams, submissions, tablist (gồm teams, submissions, history), history_with_objects=True, history_show_event=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-322-BB-02` | Phân hoạch | self.action: P2 ('list'); **kwargs: P1 | self.action = 'list'; stub super().get_context_data trả về {'base': True} | view.get_context_data() | Trả về đúng {'base': True}, không gọi pending_email_expired hay truy vấn Submission | Đúng như kết quả mong đợi | **Pass** |
| `V2-322-BB-03` | Phân hoạch | self.action: P2 (None); **kwargs: P1 | self.action = None; stub super().get_context_data trả về {'k': 'v'} | view.get_context_data(k='v') | Trả về đúng {'k': 'v'}, không bổ sung khóa detail | Đúng như kết quả mong đợi | **Pass** |
