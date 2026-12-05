# Bộ kiểm thử Hộp đen hợp nhất — V2-151 (`default_activitylog_object_link`)

- **File nguồn:** `src/pretalx/common/log.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_151_default_activitylog_object_link.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `activitylog.content_object`, `(text, url, link_text) từ activitylog_object_parts`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `activitylog.content_object` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: None/falsy → trả về None; P2: truthy → gọi activitylog_object_parts | — | không có biên số |
| `(text, url, link_text) từ activitylog_object_parts` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: có text và url; P2: text="" và có url; P3: url="" và (text hoặc link_text.strip() không rỗng); P4: text="", url="", link_text rỗng/khoảng trắng → None | — | không có biên số |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-151-BB-01` | Phân hoạch | content_object: P1 (None) | activitylog.content_object = None | default_activitylog_object_link(None, al) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-151-BB-02` | Phân hoạch | content_object: P2; parts: P1 (có text và url) | activitylog_object_parts trả về ("Proposal", "/orga/sub/1", "My Talk") | default_activitylog_object_link(None, al) | Proposal <a href="/orga/sub/1">My Talk</a> | Đúng như kết quả mong đợi | **Pass** |
| `V2-151-BB-03` | Phân hoạch | content_object: P2; parts: P2 (text="", có url) | activitylog_object_parts trả về ("", "/orga/u/1", "Alice") | default_activitylog_object_link(None, al) | <a href="/orga/u/1">Alice</a> | Đúng như kết quả mong đợi | **Pass** |
| `V2-151-BB-04` | Phân hoạch | content_object: P2; parts: P3 (url="", có text và link_text) | activitylog_object_parts trả về ("Room", "", "Hall A") | default_activitylog_object_link(None, al) | "Room Hall A" | Đúng như kết quả mong đợi | **Pass** |
| `V2-151-BB-05` | Phân hoạch | content_object: P2; parts: P4 (text="", url="", link_text="   ") | activitylog_object_parts trả về ("", "", "   ") | default_activitylog_object_link(None, al) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
