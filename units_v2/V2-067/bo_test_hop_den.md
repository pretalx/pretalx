# Bộ kiểm thử Hộp đen hợp nhất — V2-067 (`task_export_schedule_html`)

- **File nguồn:** `src/pretalx/agenda/tasks.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_067_task_export_schedule_html.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `event_id`, `cached_file_id`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `event_id` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: Event tồn tại và có current_schedule | P2: Event không tồn tại → trả về None; P3: Event tồn tại nhưng current_schedule=None → trả về None | không có biên số – chỉ phân hoạch |
| `cached_file_id` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None → xuất HTML zip trả về None; P2: tồn tại CachedFile và file zip tạo thành công → lưu vào CachedFile trả về cached_file_id | P3: có cached_file_id nhưng không tìm thấy CachedFile → trả về None; P4: tồn tại CachedFile nhưng file zip bị thiếu (FileNotFoundError) → trả về None | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-067-BB-01` | Phân hoạch | event_id: P2 (không tồn tại) | Event query trả về None | event_id=999, cached_file_id=None | Ghi LOGGER.error, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-067-BB-02` | Phân hoạch | event_id: P3 (không có schedule) | Event tồn tại, current_schedule=None | event_id=1, cached_file_id=None | Ghi LOGGER.error, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-067-BB-03` | Phân hoạch | event_id: P1; cached_file_id: P3 (không tìm thấy CachedFile) | Event có schedule, CachedFile query trả về None | event_id=1, cached_file_id='cf-missing' | Ghi LOGGER.error, không gọi export_event_html, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-067-BB-04` | Phân hoạch | event_id: P1; cached_file_id: P1 (None) | Event có schedule, CachedFile query trả về None | event_id=1, cached_file_id=None | Gọi export_event_html(event, as_zip=True), trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-067-BB-05` | Phân hoạch | event_id: P1; cached_file_id: P2 (có CachedFile & file zip) | Event có schedule, CachedFile tồn tại, file zip tồn tại | event_id=1, cached_file_id='cf-1' | Lưu file vào cached_file.file, xóa file zip tạm, trả về 'cf-1' | Đúng như kết quả mong đợi | **Pass** |
| `V2-067-BB-06` | Phân hoạch | event_id: P1; cached_file_id: P4 (thiếu file zip) | Event có schedule, CachedFile tồn tại, zip_path không tồn tại | event_id=1, cached_file_id='cf-1' | Ghi LOGGER.exception, trả về None | Đúng như kết quả mong đợi | **Pass** |
