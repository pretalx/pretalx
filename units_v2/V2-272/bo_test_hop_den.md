# Bộ kiểm thử Hộp đen hợp nhất — V2-272 (`CRUDView.permission_denied`)

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_272_CRUDView_permission_denied.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.request.event`, `self.request.user.is_anonymous`, `self.request.resolver_match.namespaces`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.request.event` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có event khác None (truthy); P2: không có event hoặc event=None | không có | không có biên số – chỉ phân hoạch |
| `self.request.user.is_anonymous` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True (người dùng ẩn danh); P2: False (đã đăng nhập) | không có | không có biên số – chỉ phân hoạch |
| `self.request.resolver_match.namespaces` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: chứa "cfp"; P2: không chứa "cfp" (ví dụ ["orga"]) | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-272-BB-01` | Phân hoạch | event: P1; is_anonymous: P1; namespaces: P1 | Stub get_login_redirect trả về redirect response | CRUDView.permission_denied(self_gia) với event=obj, is_anonymous=True, namespaces=["cfp"] | Trả về kết quả của get_login_redirect(self.request) | Đúng như kết quả mong đợi | **Pass** |
| `V2-272-BB-02` | Phân hoạch | event: P2; is_anonymous: P1; namespaces: P1 | self.request không có event (None) | CRUDView.permission_denied(self_gia) | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |
| `V2-272-BB-03` | Phân hoạch | event: P1; is_anonymous: P2; namespaces: P1 | event=obj, is_anonymous=False, namespaces=["cfp"] | CRUDView.permission_denied(self_gia) | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |
| `V2-272-BB-04` | Phân hoạch | event: P1; is_anonymous: P1; namespaces: P2 | event=obj, is_anonymous=True, namespaces=["orga"] | CRUDView.permission_denied(self_gia) | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |
