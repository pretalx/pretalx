# V2-086 · `MailDetail.get_context_data` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/mails.py` (dòng 350–378)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_086_MailDetail_get_context_data.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.history_log_entries``, ``self.permission_action``, ``self.object.has_error` (khi `edit`)`, ``self.object.state` (khi không `edit`)`, ``self.object.template_id` (khi không `edit` & `state != DRAFT`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.history_log_entries` | P1: Truthy (vd `[log1]`) → bổ sung `context["tablist"]`; P2: Falsy (`[]`/`None`) → không có `"tablist"` | không có | không có biên số – chỉ phân hoạch |
| `self.permission_action` | P1: `"edit"` → tạo `submit_buttons` & `submit_buttons_extra`; P2: Khác `"edit"` (vd `"view"`) → kiểm tra `object.state` | không có | không có biên số – chỉ phân hoạch |
| `self.object.has_error` (khi `edit`) | P1: `True` → nhãn `"Save and retry"`; P2: `False` → nhãn `"Save and send"` | không có | không có biên số – chỉ phân hoạch |
| `self.object.state` (khi không `edit`) | P1: `QueuedMailStates.DRAFT` → không tạo nút copy; P2: Khác `DRAFT` (vd `SENT`) → tạo `copy_to_draft_*` | không có | không có biên số – chỉ phân hoạch |
| `self.object.template_id` (khi không `edit` & `state != DRAFT`) | P1: Có giá trị (vd `42`) → URL `?template=42`, method `"get"`; P2: `None` → URL `urls.copy`, method `"post"` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-086-BB-01 | `history`: P1; `permission_action`: P1 (`"edit"`); `has_error`: P2 (`False`) | `history_log_entries=[1]`, `history_tablist={"history": "History"}`, `permission_action="edit"`, `object.has_error=False` | `view.get_context_data()` | Có `tablist` gồm `"email"` và `"history"`, nút gửi có nhãn `"Save and send"`, có 2 `submit_buttons_extra` | Đúng như kết quả mong đợi | Pass |
| V2-086-BB-02 | `history`: P2; `permission_action`: P1 (`"edit"`); `has_error`: P1 (`True`) | `history_log_entries=[]`, `permission_action="edit"`, `object.has_error=True` | `view.get_context_data()` | Không có `tablist`, nút gửi có nhãn `"Save and retry"`, có 2 `submit_buttons_extra` | Đúng như kết quả mong đợi | Pass |
| V2-086-BB-03 | `permission_action`: P2 (`"view"`); `state`: P2 (`SENT`); `template_id`: P1 (`42`) | `permission_action="view"`, `object.state=SENT`, `object.template_id=42` | `view.get_context_data()` | `copy_to_draft_url == "/orga/compose/?template=42"`, `copy_to_draft_method == "get"` | Đúng như kết quả mong đợi | Pass |
| V2-086-BB-04 | `permission_action`: P2 (`"view"`); `state`: P2 (`SENT`); `template_id`: P2 (`None`) | `permission_action="view"`, `object.state=SENT`, `object.template_id=None` | `view.get_context_data()` | `copy_to_draft_url == "/orga/mail/1/copy/"`, `copy_to_draft_method == "post"` | Đúng như kết quả mong đợi | Pass |
| V2-086-BB-05 | `permission_action`: P2 (`"view"`); `state`: P1 (`DRAFT`) | `permission_action="view"`, `object.state=DRAFT` | `view.get_context_data()` | Không có `submit_buttons`, không có `copy_to_draft_url` | Đúng như kết quả mong đợi | Pass |
