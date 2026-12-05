# Kiểm thử Hộp đen hợp nhất — V2-272 (`CRUDView.permission_denied`)

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_272_CRUDView_permission_denied.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.request.event | P1: có event khác None (truthy); P2: không có event hoặc event=None | không có |
| Self.request.user.is_anonymous | P1: True (người dùng ẩn danh); P2: False (đã đăng nhập) | không có |
| Self.request.resolver_match.namespaces | P1: chứa "cfp"; P2: không chứa "cfp" (ví dụ ["orga"]) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-272-BB-01` | Phân hoạch | event: P1; is_anonymous: P1; namespaces: P1 | Stub get_login_redirect trả về redirect response | CRUDView.permission_denied(self_gia) với event=obj, is_anonymous=True, namespaces=["cfp"] | Trả về kết quả của get_login_redirect(self.request) | Đúng như kết quả mong đợi | **Pass** |
| `V2-272-BB-02` | Phân hoạch | event: P2; is_anonymous: P1; namespaces: P1 | self.request không có event (None) | CRUDView.permission_denied(self_gia) | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |
| `V2-272-BB-03` | Phân hoạch | event: P1; is_anonymous: P2; namespaces: P1 | event=obj, is_anonymous=False, namespaces=["cfp"] | CRUDView.permission_denied(self_gia) | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |
| `V2-272-BB-04` | Phân hoạch | event: P1; is_anonymous: P1; namespaces: P2 | event=obj, is_anonymous=True, namespaces=["orga"] | CRUDView.permission_denied(self_gia) | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |
