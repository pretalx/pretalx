# Bộ kiểm thử Hộp đen hợp nhất — V2-086 (`MailDetail.get_context_data`)

- **File nguồn:** `src/pretalx/orga/views/mails.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_086_MailDetail_get_context_data.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.history_log_entries`, `self.permission_action`, `self.object.has_error (khi edit)`, `self.object.state (khi không edit)`, `self.object.template_id (khi không edit & state != DRAFT)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.history_log_entries` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: Truthy (vd [log1]) → bổ sung context["tablist"]; P2: Falsy ([]/None) → không có "tablist" | không có | không có biên số – chỉ phân hoạch |
| `self.permission_action` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: "edit" → tạo submit_buttons & submit_buttons_extra; P2: Khác "edit" (vd "view") → kiểm tra object.state | không có | không có biên số – chỉ phân hoạch |
| `self.object.has_error (khi edit)` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: True → nhãn "Save and retry"; P2: False → nhãn "Save and send" | không có | không có biên số – chỉ phân hoạch |
| `self.object.state (khi không edit)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: QueuedMailStates.DRAFT → không tạo nút copy; P2: Khác DRAFT (vd SENT) → tạo copy_to_draft_* | không có | không có biên số – chỉ phân hoạch |
| `self.object.template_id (khi không edit & state != DRAFT)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: Có giá trị (vd 42) → URL ?template=42, method "get"; P2: None → URL urls.copy, method "post" | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-086-BB-01` | Phân hoạch | history: P1; permission_action: P1 ("edit"); has_error: P2 (False) | history_log_entries=[1], history_tablist={"history": "History"}, permission_action="edit", object.has_error=False | view.get_context_data() | Có tablist gồm "email" và "history", nút gửi có nhãn "Save and send", có 2 submit_buttons_extra | Đúng như kết quả mong đợi | **Pass** |
| `V2-086-BB-02` | Phân hoạch | history: P2; permission_action: P1 ("edit"); has_error: P1 (True) | history_log_entries=[], permission_action="edit", object.has_error=True | view.get_context_data() | Không có tablist, nút gửi có nhãn "Save and retry", có 2 submit_buttons_extra | Đúng như kết quả mong đợi | **Pass** |
| `V2-086-BB-03` | Phân hoạch | permission_action: P2 ("view"); state: P2 (SENT); template_id: P1 (42) | permission_action="view", object.state=SENT, object.template_id=42 | view.get_context_data() | copy_to_draft_url == "/orga/compose/?template=42", copy_to_draft_method == "get" | Đúng như kết quả mong đợi | **Pass** |
| `V2-086-BB-04` | Phân hoạch | permission_action: P2 ("view"); state: P2 (SENT); template_id: P2 (None) | permission_action="view", object.state=SENT, object.template_id=None | view.get_context_data() | copy_to_draft_url == "/orga/mail/1/copy/", copy_to_draft_method == "post" | Đúng như kết quả mong đợi | **Pass** |
| `V2-086-BB-05` | Phân hoạch | permission_action: P2 ("view"); state: P1 (DRAFT) | permission_action="view", object.state=DRAFT | view.get_context_data() | Không có submit_buttons, không có copy_to_draft_url | Đúng như kết quả mong đợi | **Pass** |
