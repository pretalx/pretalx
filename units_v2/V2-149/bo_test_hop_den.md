# Bộ kiểm thử Hộp đen hợp nhất — V2-149 (`log_settings_changes`)

- **File nguồn:** `src/pretalx/common/log.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_149_log_settings_changes.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `Trạng thái custom_css trước/sau yield`, `force & kết quả obj.log_action`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `Trạng thái custom_css trước/sau yield` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: old_data.get("custom_css") == new_data.get("custom_css") → không gọi custom_css_text; P2: khác nhau → thay cả hai bằng custom_css_text(...) | — | không có biên số |
| `force & kết quả obj.log_action` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: force=False, log=None → gọi log_action 1 lần; P2: force=True, log truthy → gọi log_action 1 lần; P3: force=True, log=None → gọi log_action lần 2 không có old_data/new_data | — | kiểu bool – không có biên |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-149-BB-01` | Phân hoạch | custom_css: P1 (không đổi); force/log: P1 (force=False, log=None) | old_data={"a": 1}, new_data={"a": 2}, log_action trả về None | with log_settings_changes(obj, "act", person=u): pass | Không gọi custom_css_text; gọi obj.log_action 1 lần với old_data, new_data, orga=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-149-BB-02` | Phân hoạch | custom_css: P2 (thay đổi); force/log: P2 (force=True, log=truthy) | old_data={"custom_css": "a.css"}, new_data={"custom_css": "b.css"}, log_action trả về log | with log_settings_changes(obj, "act", person=u, forms=(f1,), force=True): pass | Gọi custom_css_text cho old_obj và obj; gọi log_action 1 lần với nội dung CSS | Đúng như kết quả mong đợi | **Pass** |
| `V2-149-BB-03` | Phân hoạch | custom_css: P1 (không đổi); force/log: P3 (force=True, log=None) | old_data == new_data, log_action trả về None | with log_settings_changes(obj, "act", person=u, force=True): pass | Gọi obj.log_action 2 lần: lần 1 có old_data/new_data, lần 2 chỉ có (action, person=u, orga=True) | Đúng như kết quả mong đợi | **Pass** |
