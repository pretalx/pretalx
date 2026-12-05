# U276 · `error_view` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/errors.py` (dòng 106–123)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U276_error_view.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `status_code`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`status_code`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| status_code | P1: 4031 -> handle_csrf_failure; P2: 500 -> handle_500; P3: 400/403/404 -> error_view_function | P4: mã khác (401, 405, 4030, 4032...) -> KeyError | 399, 400, 401; 402, 403, 404, 405; 499, 500, 501; 4030, 4031, 4032 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U276-BB-01 | status_code: P1 | - | error_view(4031) | Trả đúng đối tượng hàm handle_csrf_failure | Đúng như kết quả mong đợi | Pass |
| U276-BB-02 | status_code: P2 | - | error_view(500) | Trả đúng hàm handle_500 | Đúng như kết quả mong đợi | Pass |
| U276-BB-03 | status_code: P3 | - | error_view(404)(request) | Hàm trả về gọi handle_404(request, exception=Http404()); response status 404 | Đúng như kết quả mong đợi | Pass |
| U276-BB-04 | status_code: P4 | - | error_view(418) | Ném KeyError [NGHI LỖI: mã không hỗ trợ ném KeyError thô thay vì lỗi có thông điệp rõ] | Đúng như kết quả mong đợi | Pass |
