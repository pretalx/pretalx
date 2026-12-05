# Kiểm thử Hộp đen hợp nhất — V2-086 (`MailDetail.get_context_data`)

- **File nguồn:** `src/pretalx/orga/views/mails.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_086_MailDetail_get_context_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.history_log_entries | P1: Truthy (vd [log1]) → bổ sung context["tablist"]; P2: Falsy ([]/None) → không có "tablist" | không có |
| Self.permission_action | P1: "edit" → tạo submit_buttons & submit_buttons_extra; P2: Khác "edit" (vd "view") → kiểm tra object.state | không có |
| Self.object.has_error (khi edit) | P1: True → nhãn "Save and retry"; P2: False → nhãn "Save and send" | không có |
| Self.object.state (khi không edit) | P1: QueuedMailStates.DRAFT → không tạo nút copy; P2: Khác DRAFT (vd SENT) → tạo copy_to_draft_* | không có |
| Self.object.template_id (khi không edit & state != DRAFT) | P1: Có giá trị (vd 42) → URL ?template=42, method "get"; P2: None → URL urls.copy, method "post" | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-086-BB-01` | Phân hoạch | history: P1; permission_action: P1 ("edit"); has_error: P2 (False) | history_log_entries=[1], history_tablist={"history": "History"}, permission_action="edit", object.has_error=False | view.get_context_data() | Có tablist gồm "email" và "history", nút gửi có nhãn "Save and send", có 2 submit_buttons_extra | Đúng như kết quả mong đợi | **Pass** |
| `V2-086-BB-02` | Phân hoạch | history: P2; permission_action: P1 ("edit"); has_error: P1 (True) | history_log_entries=[], permission_action="edit", object.has_error=True | view.get_context_data() | Không có tablist, nút gửi có nhãn "Save and retry", có 2 submit_buttons_extra | Đúng như kết quả mong đợi | **Pass** |
| `V2-086-BB-03` | Phân hoạch | permission_action: P2 ("view"); state: P2 (SENT); template_id: P1 (42) | permission_action="view", object.state=SENT, object.template_id=42 | view.get_context_data() | copy_to_draft_url == "/orga/compose/?template=42", copy_to_draft_method == "get" | Đúng như kết quả mong đợi | **Pass** |
| `V2-086-BB-04` | Phân hoạch | permission_action: P2 ("view"); state: P2 (SENT); template_id: P2 (None) | permission_action="view", object.state=SENT, object.template_id=None | view.get_context_data() | copy_to_draft_url == "/orga/mail/1/copy/", copy_to_draft_method == "post" | Đúng như kết quả mong đợi | **Pass** |
| `V2-086-BB-05` | Phân hoạch | permission_action: P2 ("view"); state: P1 (DRAFT) | permission_action="view", object.state=DRAFT | view.get_context_data() | Không có submit_buttons, không có copy_to_draft_url | Đúng như kết quả mong đợi | **Pass** |
