# U206 · `StaleTolerantGenericForeignKeyDescriptor.__get__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/models/fields.py` (dòng 44–54)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U206_StaleTolerantGenericForeignKeyDescriptor___get.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `instance`, `content type của instance`, `instance._state.fetch_mode`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| instance | P1: None (truy cập qua class) → super | - | không có biên số – chỉ phân hoạch |
| content type của instance | P1: model còn cài đặt; P2: content_type_id None | P3: model đã bị gỡ (model_class() None) → None | không có biên số – chỉ phân hoạch |
| instance._state.fetch_mode | P1: khác FETCH_RAISE; P2: FETCH_RAISE → tạm đổi FETCH_ONE | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U206-BB-01 | instance: P1 | - | ActivityLog.content_object (truy cập qua class) | Trả về chính descriptor (hành vi của GenericForeignKeyDescriptor) | Đúng như kết quả mong đợi | Pass |
| U206-BB-02 | content type của instance: P1; instance._state.fetch_mode: P1 | log trỏ Submission tồn tại; fetch_mode mặc định | log.content_object | Trả về đối tượng Submission | Đúng như kết quả mong đợi | Pass |
| U206-BB-03 | content type của instance: P2; instance._state.fetch_mode: P1 | log.content_type_id=None | log.content_object | Trả về None qua super() (không ném lỗi) | Đúng như kết quả mong đợi | Pass |
| U206-BB-04 | content type của instance: P1; instance._state.fetch_mode: P2 | log._state.fetch_mode=FETCH_RAISE, trỏ Submission tồn tại | log.content_object | Trả về Submission (không ném FieldFetchBlocked); sau đó fetch_mode khôi phục FETCH_RAISE | Đúng như kết quả mong đợi | Pass |
| U206-BB-05 | content type của instance: P3 | ActivityLog có content_type trỏ ContentType của plugin đã gỡ | log.content_object | Trả về None; cache của field đặt None; không ném exception | Đúng như kết quả mong đợi | Pass |
