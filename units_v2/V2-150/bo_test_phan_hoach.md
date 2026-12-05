# V2-150 · `default_activitylog_display` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/log.py` (dòng 474–484)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_150_default_activitylog_display.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``activitylog.action_type``, ``activitylog.data` (khi `action_type` thuộc `TEMPLATE_LOG_NAMES`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `activitylog.action_type` | P1: thuộc `TEMPLATE_LOG_NAMES`; P2: thuộc `LOG_ALIASES` (ánh xạ vào `LOG_NAMES`); P3: thuộc `LOG_NAMES` trực tiếp; P4: không thuộc bảng nào → `None` | — | không có biên số |
| `activitylog.data` (khi `action_type` thuộc `TEMPLATE_LOG_NAMES`) | P1: `dict` chứa đủ mọi placeholder (có thể dư khóa phụ) → trả về chuỗi đã format; P2: `dict` thiếu placeholder → rơi xuống `LOG_ALIASES`/`LOG_NAMES`; P3: không phải `dict` (`None`, `list`) → rơi xuống `LOG_ALIASES`/`LOG_NAMES` | — | không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-150-BB-01 | `action_type`: P1 (`TEMPLATE_LOG_NAMES`); `data`: P1 (`dict` đủ placeholder) | `TEMPLATE_LOG_NAMES={"evt.del": "Event {name} ({slug}) deleted."}` | `default_activitylog_display(None, log(action_type="evt.del", data={"name": "Conf", "slug": "c26", "extra": 1}))` | `"Event Conf (c26) deleted."` | Đúng như kết quả mong đợi | Pass |
| V2-150-BB-02 | `action_type`: P1 (`TEMPLATE_LOG_NAMES`); `data`: P2 (`dict` thiếu placeholder) | `TEMPLATE_LOG_NAMES={"evt.del": "Event {name} ({slug})"}`, `LOG_NAMES={"evt.del": "Fallback text"}` | `default_activitylog_display(None, log(action_type="evt.del", data={"name": "Conf"}))` | `"Fallback text"` | Đúng như kết quả mong đợi | Pass |
| V2-150-BB-03 | `action_type`: P1 (`TEMPLATE_LOG_NAMES`); `data`: P3 (`None`) | `TEMPLATE_LOG_NAMES={"evt.del": "Event {name}"}`, `LOG_NAMES={}` | `default_activitylog_display(None, log(action_type="evt.del", data=None))` | `None` | Đúng như kết quả mong đợi | Pass |
| V2-150-BB-04 | `action_type`: P2 (`LOG_ALIASES`) | `LOG_ALIASES={"old.act": "new.act"}`, `LOG_NAMES={"new.act": "Aliased message"}` | `default_activitylog_display(None, log(action_type="old.act", data=None))` | `"Aliased message"` | Đúng như kết quả mong đợi | Pass |
| V2-150-BB-05 | `action_type`: P3 (`LOG_NAMES` trực tiếp) | `LOG_NAMES={"cfp.update": "CfP updated."}` | `default_activitylog_display(None, log(action_type="cfp.update", data=None))` | `"CfP updated."` | Đúng như kết quả mong đợi | Pass |
| V2-150-BB-06 | `action_type`: P4 (không thuộc bảng nào) | `action_type="unknown.action"` | `default_activitylog_display(None, log(action_type="unknown.action", data={}))` | `None` | Đúng như kết quả mong đợi | Pass |
