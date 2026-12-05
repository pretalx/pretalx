# Bộ kiểm thử Hộp đen hợp nhất — V2-152 (`StaleTolerantGenericForeignKeyDescriptor.__get__`)

- **File nguồn:** `src/pretalx/common/models/fields.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_152_StaleTolerantGenericForeignKeyDescriptor___get.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `instance`, `content type của instance`, `instance._state.fetch_mode`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `instance` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None (truy cập qua class) → super | - | không có biên số – chỉ phân hoạch |
| `content type của instance` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: model còn cài đặt; P2: content_type_id None | P3: model đã bị gỡ (model_class() None) → None | không có biên số – chỉ phân hoạch |
| `instance._state.fetch_mode` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: khác FETCH_RAISE; P2: FETCH_RAISE → tạm đổi FETCH_ONE | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U206-BB-01` | Phân hoạch | instance: P1 | - | ActivityLog.content_object (truy cập qua class) | Trả về chính descriptor (hành vi của GenericForeignKeyDescriptor) | Đúng như kết quả mong đợi | **Pass** |
| `U206-BB-02` | Phân hoạch | content type của instance: P1; instance._state.fetch_mode: P1 | log trỏ Submission tồn tại; fetch_mode mặc định | log.content_object | Trả về đối tượng Submission | Đúng như kết quả mong đợi | **Pass** |
| `U206-BB-03` | Phân hoạch | content type của instance: P2; instance._state.fetch_mode: P1 | log.content_type_id=None | log.content_object | Trả về None qua super() (không ném lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `U206-BB-04` | Phân hoạch | content type của instance: P1; instance._state.fetch_mode: P2 | log._state.fetch_mode=FETCH_RAISE, trỏ Submission tồn tại | log.content_object | Trả về Submission (không ném FieldFetchBlocked); sau đó fetch_mode khôi phục FETCH_RAISE | Đúng như kết quả mong đợi | **Pass** |
| `U206-BB-05` | Phân hoạch | content type của instance: P3 | ActivityLog có content_type trỏ ContentType của plugin đã gỡ | log.content_object | Trả về None; cache của field đặt None; không ném exception | Đúng như kết quả mong đợi | **Pass** |
