# V2-067 · `task_export_schedule_html` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/agenda/tasks.py` (dòng 18–54)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_067_task_export_schedule_html.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `event_id`, `cached_file_id`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| event_id | P1: Event tồn tại và có current_schedule | P2: Event không tồn tại → trả về None; P3: Event tồn tại nhưng current_schedule=None → trả về None | không có biên số – chỉ phân hoạch |
| cached_file_id | P1: None → xuất HTML zip, trả về None; P2: tồn tại CachedFile và file zip tạo thành công → lưu vào CachedFile, trả về cached_file_id | P3: có cached_file_id nhưng không tìm thấy CachedFile → trả về None; P4: tồn tại CachedFile nhưng file zip bị thiếu (FileNotFoundError) → trả về None | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-067-BB-01 | event_id: P2 (không tồn tại) | Event query trả về None | event_id=999, cached_file_id=None | Ghi LOGGER.error, trả về None | Đúng như kết quả mong đợi | Pass |
| V2-067-BB-02 | event_id: P3 (không có schedule) | Event tồn tại, current_schedule=None | event_id=1, cached_file_id=None | Ghi LOGGER.error, trả về None | Đúng như kết quả mong đợi | Pass |
| V2-067-BB-03 | event_id: P1; cached_file_id: P3 (không tìm thấy CachedFile) | Event có schedule, CachedFile query trả về None | event_id=1, cached_file_id='cf-missing' | Ghi LOGGER.error, không gọi export_event_html, trả về None | Đúng như kết quả mong đợi | Pass |
| V2-067-BB-04 | event_id: P1; cached_file_id: P1 (None) | Event có schedule, CachedFile query trả về None | event_id=1, cached_file_id=None | Gọi export_event_html(event, as_zip=True), trả về None | Đúng như kết quả mong đợi | Pass |
| V2-067-BB-05 | event_id: P1; cached_file_id: P2 (có CachedFile & file zip) | Event có schedule, CachedFile tồn tại, file zip tồn tại | event_id=1, cached_file_id='cf-1' | Lưu file vào cached_file.file, xóa file zip tạm, trả về 'cf-1' | Đúng như kết quả mong đợi | Pass |
| V2-067-BB-06 | event_id: P1; cached_file_id: P4 (thiếu file zip) | Event có schedule, CachedFile tồn tại, zip_path không tồn tại | event_id=1, cached_file_id='cf-1' | Ghi LOGGER.exception, trả về None | Đúng như kết quả mong đợi | Pass |
