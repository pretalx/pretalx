# Bộ kiểm thử Hộp đen hợp nhất — V2-150 (`default_activitylog_display`)

- **File nguồn:** `src/pretalx/common/log.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_150_default_activitylog_display.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `activitylog.action_type`, `activitylog.data (khi action_type thuộc TEMPLATE_LOG_NAMES)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `activitylog.action_type` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: thuộc TEMPLATE_LOG_NAMES; P2: thuộc LOG_ALIASES; P3: thuộc LOG_NAMES trực tiếp; P4: không thuộc bảng nào → None | — | không có biên số |
| `activitylog.data (khi action_type thuộc TEMPLATE_LOG_NAMES)` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: dict đủ placeholder → format; P2: dict thiếu placeholder → fallback; P3: không phải dict (None/list) → fallback | — | không có biên số |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-150-BB-01` | Phân hoạch | action_type: P1 (TEMPLATE_LOG_NAMES); data: P1 (dict đủ placeholder) | TEMPLATE_LOG_NAMES={"evt.del": "Event {name} ({slug}) deleted."} | default_activitylog_display(None, log(action_type="evt.del", data={"name": "Conf", "slug": "c26", "extra": 1})) | "Event Conf (c26) deleted." | Đúng như kết quả mong đợi | **Pass** |
| `V2-150-BB-02` | Phân hoạch | action_type: P1 (TEMPLATE_LOG_NAMES); data: P2 (dict thiếu placeholder) | TEMPLATE_LOG_NAMES={"evt.del": "Event {name} ({slug})"}, LOG_NAMES={"evt.del": "Fallback text"} | default_activitylog_display(None, log(action_type="evt.del", data={"name": "Conf"})) | "Fallback text" | Đúng như kết quả mong đợi | **Pass** |
| `V2-150-BB-03` | Phân hoạch | action_type: P1 (TEMPLATE_LOG_NAMES); data: P3 (None) | TEMPLATE_LOG_NAMES={"evt.del": "Event {name}"}, LOG_NAMES={} | default_activitylog_display(None, log(action_type="evt.del", data=None)) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-150-BB-04` | Phân hoạch | action_type: P2 (LOG_ALIASES) | LOG_ALIASES={"old.act": "new.act"}, LOG_NAMES={"new.act": "Aliased message"} | default_activitylog_display(None, log(action_type="old.act", data=None)) | "Aliased message" | Đúng như kết quả mong đợi | **Pass** |
| `V2-150-BB-05` | Phân hoạch | action_type: P3 (LOG_NAMES trực tiếp) | LOG_NAMES={"cfp.update": "CfP updated."} | default_activitylog_display(None, log(action_type="cfp.update", data=None)) | "CfP updated." | Đúng như kết quả mong đợi | **Pass** |
| `V2-150-BB-06` | Phân hoạch | action_type: P4 (không thuộc bảng nào) | action_type="unknown.action" | default_activitylog_display(None, log(action_type="unknown.action", data={})) | None | Đúng như kết quả mong đợi | **Pass** |
