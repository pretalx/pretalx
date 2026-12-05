# Bộ kiểm thử Hộp đen hợp nhất — V2-373 (`get_full_notifications`)

- **File nguồn:** `src/pretalx/schedule/domain/notifications.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_373_get_full_notifications.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `event.current_schedule`, `speaker`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `event.current_schedule` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có | P2: None | không có biên số – chỉ phân hoạch |
| `speaker` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: speaker có talk; P2: speaker không có talk trong lịch hiện tại | P3: None | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U302-BB-01` | Phân hoạch | current: P1; speaker: P1 | current_schedule có slot A (sp), slot B (người khác) | get_full_notifications(sp, event) | create = queryset chỉ chứa slot A; update == [] | Đúng như kết quả mong đợi | **Pass** |
| `U302-BB-02` | Phân hoạch | current: P1; speaker: P2 | sp chỉ có talk ở WIP | get_full_notifications(sp, event) | create rỗng; update [] | Đúng như kết quả mong đợi | **Pass** |
| `U302-BB-03` | Phân hoạch | current: P2 | Event chưa release | get_full_notifications(sp, event) | {'create': [], 'update': []} | Đúng như kết quả mong đợi | **Pass** |
| `U302-BB-04` | Phân hoạch | speaker: P3 | Event đã release | get_full_notifications(None, event) | {'create': [], 'update': []} | Đúng như kết quả mong đợi | **Pass** |
