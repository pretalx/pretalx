# Kiểm thử Hộp đen hợp nhất — V2-135 (`get_api_version_from_request`)

- **File nguồn:** `src/pretalx/api/versions.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_135_get_api_version_from_request.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.headers.get('pretalx-version') | P1: phiên bản hợp lệ ('v1', 'v2', 'v-next'); P2: vắng/rỗng (None/'' → fallback) | P3: phiên bản đã gỡ ('LEGACY') hoặc không hỗ trợ ('v99') → APIException |
| Request.auth | P1: None; P2: có auth với version=''/None (tự động lưu version); P3: có auth với version hợp lệ đã đặt sẵn (không lưu lại) | P4: có auth với version không hỗ trợ (khi không có header) → APIException |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-135-BB-01` | Phân hoạch | header: P1 ('v1'); auth: P1 (None) | headers={'pretalx-version': 'v1'}, auth=None | get_api_version_from_request(request) | Trả về 'v1' | Đúng như kết quả mong đợi | **Pass** |
| `V2-135-BB-02` | Phân hoạch | header: P2 (None); auth: P3 (version='v1') | headers={}, auth.version='v1' | get_api_version_from_request(request) | Trả về 'v1', KHÔNG gọi auth.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-135-BB-03` | Phân hoạch | header: P2 (None); auth: P1 (None) | headers={}, auth=None | get_api_version_from_request(request) | Trả về CURRENT_VERSION ('v2') | Đúng như kết quả mong đợi | **Pass** |
| `V2-135-BB-04` | Phân hoạch | header: P2 (None); auth: P2 (version=None) | headers={}, auth.version=None | get_api_version_from_request(request) | Trả về 'v2', gán auth.version='v2', gọi auth.save(update_fields=['version']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-135-BB-05` | Phân hoạch | header: P1 ('v-next'); auth: P3 (version='v1') | headers={'pretalx-version': 'v-next'}, auth.version='v1' | get_api_version_from_request(request) | Ưu tiên header, trả về 'v-next', KHÔNG gọi auth.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-135-BB-06` | Phân hoạch | header: P3 ('LEGACY' | Invalid); auth: P1 | headers={'pretalx-version': 'LEGACY'}, auth=None | get_api_version_from_request(request) | Ném APIException chứa thông báo 'API version LEGACY has been removed' | **Đúng như kết quả mong đợi** |
| `V2-135-BB-07` | Phân hoạch | header: P2; auth: P4 (version='v99' | Invalid) | headers={}, auth.version='v99' | get_api_version_from_request(request) | Ném APIException chứa 'Unsupported version: v99' | **Đúng như kết quả mong đợi** |
