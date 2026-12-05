# Kiểm thử Hộp đen hợp nhất — V2-209 (`api_exception_handler`)

- **File nguồn:** `src/pretalx/api/exceptions.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_209_api_exception_handler.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Exc | P1: thuộc exceptions.APIException (ví dụ ValidationError, PermissionDenied); P2: ngoại lệ không thuộc APIException (ví dụ ValueError, Http404) | — |
| Context | P1: dict ngữ cảnh DRF ({} hoặc chứa view/request) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-209-BB-01` | Phân hoạch | exc: P1; context: P1 | Theo dõi logger.debug | api_exception_handler(exceptions.PermissionDenied("Forbidden"), {}) | Ghi logger.debug với status_code=403 và JSON của detail; trả về DRF Response mã 403 | Đúng như kết quả mong đợi | **Pass** |
| `V2-209-BB-02` | Phân hoạch | exc: P1 (detail dạng dict); context: P1 | Theo dõi logger.debug | api_exception_handler(exceptions.ValidationError({"name": ["Required"]}), {"view": None}) | Ghi logger.debug với status_code=400 và JSON dict detail; trả về DRF Response mã 400 | Đúng như kết quả mong đợi | **Pass** |
| `V2-209-BB-03` | Phân hoạch | exc: P2; context: P1 | Theo dõi logger.debug | api_exception_handler(ValueError("boom"), {}) | Không gọi logger.debug; trả về None từ exception_handler | Đúng như kết quả mong đợi | **Pass** |
