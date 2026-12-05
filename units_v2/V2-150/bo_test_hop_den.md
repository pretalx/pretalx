# Kiểm thử Hộp đen hợp nhất — V2-150 (`default_activitylog_display`)

- **File nguồn:** `src/pretalx/common/log.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_150_default_activitylog_display.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Activitylog.action_type | P1: thuộc TEMPLATE_LOG_NAMES; P2: thuộc LOG_ALIASES; P3: thuộc LOG_NAMES trực tiếp; P4: không thuộc bảng nào → None | — |
| Activitylog.data (khi action_type thuộc TEMPLATE_LOG_NAMES) | P1: dict đủ placeholder → format; P2: dict thiếu placeholder → fallback; P3: không phải dict (None/list) → fallback | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-150-BB-01` | Phân hoạch | action_type: P1 (TEMPLATE_LOG_NAMES); data: P1 (dict đủ placeholder) | TEMPLATE_LOG_NAMES={"evt.del": "Event {name} ({slug}) deleted."} | default_activitylog_display(None, log(action_type="evt.del", data={"name": "Conf", "slug": "c26", "extra": 1})) | "Event Conf (c26) deleted." | Đúng như kết quả mong đợi | **Pass** |
| `V2-150-BB-02` | Phân hoạch | action_type: P1 (TEMPLATE_LOG_NAMES); data: P2 (dict thiếu placeholder) | TEMPLATE_LOG_NAMES={"evt.del": "Event {name} ({slug})"}, LOG_NAMES={"evt.del": "Fallback text"} | default_activitylog_display(None, log(action_type="evt.del", data={"name": "Conf"})) | "Fallback text" | Đúng như kết quả mong đợi | **Pass** |
| `V2-150-BB-03` | Phân hoạch | action_type: P1 (TEMPLATE_LOG_NAMES); data: P3 (None) | TEMPLATE_LOG_NAMES={"evt.del": "Event {name}"}, LOG_NAMES={} | default_activitylog_display(None, log(action_type="evt.del", data=None)) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-150-BB-04` | Phân hoạch | action_type: P2 (LOG_ALIASES) | LOG_ALIASES={"old.act": "new.act"}, LOG_NAMES={"new.act": "Aliased message"} | default_activitylog_display(None, log(action_type="old.act", data=None)) | "Aliased message" | Đúng như kết quả mong đợi | **Pass** |
| `V2-150-BB-05` | Phân hoạch | action_type: P3 (LOG_NAMES trực tiếp) | LOG_NAMES={"cfp.update": "CfP updated."} | default_activitylog_display(None, log(action_type="cfp.update", data=None)) | "CfP updated." | Đúng như kết quả mong đợi | **Pass** |
| `V2-150-BB-06` | Phân hoạch | action_type: P4 (không thuộc bảng nào) | action_type="unknown.action" | default_activitylog_display(None, log(action_type="unknown.action", data={})) | None | Đúng như kết quả mong đợi | **Pass** |
