# Kiểm thử Hộp đen hợp nhất — V2-152 (`StaleTolerantGenericForeignKeyDescriptor.__get__`)

- **File nguồn:** `src/pretalx/common/models/fields.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_152_StaleTolerantGenericForeignKeyDescriptor___get.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Instance | P1: None (truy cập qua class) → super | — |
| Content type của instance | P1: model còn cài đặt; P2: content_type_id None | P3: model đã bị gỡ (model_class() None) → None |
| Instance._state.fetch_mode | P1: khác FETCH_RAISE; P2: FETCH_RAISE → tạm đổi FETCH_ONE | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-152-BB-01` | Phân hoạch | instance: P1 | - | ActivityLog.content_object (truy cập qua class) | Trả về chính descriptor (hành vi của GenericForeignKeyDescriptor) | Đúng như kết quả mong đợi | **Pass** |
| `V2-152-BB-02` | Phân hoạch | content type của instance: P1; instance._state.fetch_mode: P1 | log trỏ Submission tồn tại; fetch_mode mặc định | log.content_object | Trả về đối tượng Submission | Đúng như kết quả mong đợi | **Pass** |
| `V2-152-BB-03` | Phân hoạch | content type của instance: P2; instance._state.fetch_mode: P1 | log.content_type_id=None | log.content_object | Trả về None qua super() (không ném lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `V2-152-BB-04` | Phân hoạch | content type của instance: P1; instance._state.fetch_mode: P2 | log._state.fetch_mode=FETCH_RAISE, trỏ Submission tồn tại | log.content_object | Trả về Submission (không ném FieldFetchBlocked); sau đó fetch_mode khôi phục FETCH_RAISE | Đúng như kết quả mong đợi | **Pass** |
| `V2-152-BB-05` | Phân hoạch | content type của instance: P3 | ActivityLog có content_type trỏ ContentType của plugin đã gỡ | log.content_object | Trả về None; cache của field đặt None; không ném exception | Đúng như kết quả mong đợi | **Pass** |
