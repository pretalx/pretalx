# Kiểm thử Hộp đen hợp nhất — V2-149 (`log_settings_changes`)

- **File nguồn:** `src/pretalx/common/log.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_149_log_settings_changes.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Trạng thái custom_css trước/sau yield | P1: old_data.get("custom_css") == new_data.get("custom_css") → không gọi custom_css_text; P2: khác nhau → thay cả hai bằng custom_css_text(...) | — |
| Force & kết quả obj.log_action | P1: force=False, log=None → gọi log_action 1 lần; P2: force=True, log truthy → gọi log_action 1 lần; P3: force=True, log=None → gọi log_action lần 2 không có old_data/new_data | — |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-149-BB-01` | Phân hoạch | custom_css: P1 (không đổi); force/log: P1 (force=False, log=None) | old_data={"a": 1}, new_data={"a": 2}, log_action trả về None | with log_settings_changes(obj, "act", person=u): pass | Không gọi custom_css_text; gọi obj.log_action 1 lần với old_data, new_data, orga=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-149-BB-02` | Phân hoạch | custom_css: P2 (thay đổi); force/log: P2 (force=True, log=truthy) | old_data={"custom_css": "a.css"}, new_data={"custom_css": "b.css"}, log_action trả về log | with log_settings_changes(obj, "act", person=u, forms=(f1,), force=True): pass | Gọi custom_css_text cho old_obj và obj; gọi log_action 1 lần với nội dung CSS | Đúng như kết quả mong đợi | **Pass** |
| `V2-149-BB-03` | Phân hoạch | custom_css: P1 (không đổi); force/log: P3 (force=True, log=None) | old_data == new_data, log_action trả về None | with log_settings_changes(obj, "act", person=u, force=True): pass | Gọi obj.log_action 2 lần: lần 1 có old_data/new_data, lần 2 chỉ có (action, person=u, orga=True) | Đúng như kết quả mong đợi | **Pass** |
