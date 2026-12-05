# Bộ kiểm thử Hộp đen hợp nhất — V2-322 (`AdminUserView.get_context_data`)

- **File nguồn:** `src/pretalx/orga/views/admin.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_322_AdminUserView_get_context_data.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.action`, `**kwargs`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.action` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: 'detail' → bổ sung đầy đủ thông tin chi tiết user (pending_email_expired, teams, submissions, tablist, history_with_objects, history_show_event); P2: khác 'detail' (ví dụ 'list', 'update', None) → chỉ trả về context lớp cha | không có phân hoạch không hợp lệ | không có biên số – chỉ phân hoạch |
| `**kwargs` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: không có hoặc có tham số bổ sung truyền qua super().get_context_data(**kwargs) | không có phân hoạch không hợp lệ | không có biên số |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-322-BB-01` | Phân hoạch | self.action: P1; **kwargs: P1 | self.action = 'detail'; self.object = user; self.history_tablist = {'history': 'History'}; stub super().get_context_data, pending_email_expired, Submission.objects | view.get_context_data(extra=1) | Dict chứa extra=1, pending_email_expired, teams, submissions, tablist (gồm teams, submissions, history), history_with_objects=True, history_show_event=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-322-BB-02` | Phân hoạch | self.action: P2 ('list'); **kwargs: P1 | self.action = 'list'; stub super().get_context_data trả về {'base': True} | view.get_context_data() | Trả về đúng {'base': True}, không gọi pending_email_expired hay truy vấn Submission | Đúng như kết quả mong đợi | **Pass** |
| `V2-322-BB-03` | Phân hoạch | self.action: P2 (None); **kwargs: P1 | self.action = None; stub super().get_context_data trả về {'k': 'v'} | view.get_context_data(k='v') | Trả về đúng {'k': 'v'}, không bổ sung khóa detail | Đúng như kết quả mong đợi | **Pass** |
