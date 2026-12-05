# Bộ kiểm thử Hộp đen hợp nhất — V2-135 (`get_api_version_from_request`)

- **File nguồn:** `src/pretalx/api/versions.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_135_get_api_version_from_request.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `request.headers.get('pretalx-version')`, `request.auth`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `request.headers.get('pretalx-version')` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: phiên bản hợp lệ ('v1', 'v2', 'v-next'); P2: vắng/rỗng (None/'' → fallback) | P3: phiên bản đã gỡ ('LEGACY') hoặc không hỗ trợ ('v99') → APIException | không có biên số – chỉ phân hoạch |
| `request.auth` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None; P2: có auth với version=''/None (tự động lưu version); P3: có auth với version hợp lệ đã đặt sẵn (không lưu lại) | P4: có auth với version không hỗ trợ (khi không có header) → APIException | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-135-BB-01` | Phân hoạch | header: P1 ('v1'); auth: P1 (None) | headers={'pretalx-version': 'v1'}, auth=None | get_api_version_from_request(request) | Trả về 'v1' | Đúng như kết quả mong đợi | **Pass** |
| `V2-135-BB-02` | Phân hoạch | header: P2 (None); auth: P3 (version='v1') | headers={}, auth.version='v1' | get_api_version_from_request(request) | Trả về 'v1', KHÔNG gọi auth.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-135-BB-03` | Phân hoạch | header: P2 (None); auth: P1 (None) | headers={}, auth=None | get_api_version_from_request(request) | Trả về CURRENT_VERSION ('v2') | Đúng như kết quả mong đợi | **Pass** |
| `V2-135-BB-04` | Phân hoạch | header: P2 (None); auth: P2 (version=None) | headers={}, auth.version=None | get_api_version_from_request(request) | Trả về 'v2', gán auth.version='v2', gọi auth.save(update_fields=['version']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-135-BB-05` | Phân hoạch | header: P1 ('v-next'); auth: P3 (version='v1') | headers={'pretalx-version': 'v-next'}, auth.version='v1' | get_api_version_from_request(request) | Ưu tiên header, trả về 'v-next', KHÔNG gọi auth.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-135-BB-06` | Phân hoạch | header: P3 ('LEGACY' | Invalid); auth: P1 | headers={'pretalx-version': 'LEGACY'}, auth=None | get_api_version_from_request(request) | Ném APIException chứa thông báo 'API version LEGACY has been removed' | **Đúng như kết quả mong đợi** |
| `V2-135-BB-07` | Phân hoạch | header: P2; auth: P4 (version='v99' | Invalid) | headers={}, auth.version='v99' | get_api_version_from_request(request) | Ném APIException chứa 'Unsupported version: v99' | **Đúng như kết quả mong đợi** |
