# Bộ kiểm thử Hộp đen hợp nhất — V2-209 (`api_exception_handler`)

- **File nguồn:** `src/pretalx/api/exceptions.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_209_api_exception_handler.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `exc`, `context`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `exc` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: thuộc exceptions.APIException (ví dụ ValidationError, PermissionDenied); P2: ngoại lệ không thuộc APIException (ví dụ ValueError, Http404) | — | không có biên số – chỉ phân hoạch |
| `context` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: dict ngữ cảnh DRF ({} hoặc chứa view/request) | — | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-209-BB-01` | Phân hoạch | exc: P1; context: P1 | Theo dõi logger.debug | api_exception_handler(exceptions.PermissionDenied("Forbidden"), {}) | Ghi logger.debug với status_code=403 và JSON của detail; trả về DRF Response mã 403 | Đúng như kết quả mong đợi | **Pass** |
| `V2-209-BB-02` | Phân hoạch | exc: P1 (detail dạng dict); context: P1 | Theo dõi logger.debug | api_exception_handler(exceptions.ValidationError({"name": ["Required"]}), {"view": None}) | Ghi logger.debug với status_code=400 và JSON dict detail; trả về DRF Response mã 400 | Đúng như kết quả mong đợi | **Pass** |
| `V2-209-BB-03` | Phân hoạch | exc: P2; context: P1 | Theo dõi logger.debug | api_exception_handler(ValueError("boom"), {}) | Không gọi logger.debug; trả về None từ exception_handler | Đúng như kết quả mong đợi | **Pass** |
