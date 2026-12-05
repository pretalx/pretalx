# Kiểm thử Hộp đen hợp nhất — V2-372 (`update_unreleased_schedule_changes`)

- **File nguồn:** `src/pretalx/schedule/domain/changes.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_372_update_unreleased_schedule_changes.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Event | P1: đối tượng event hợp lệ (có wip_schedule, cache.set) | P2: event=None → AttributeError |
| Value | P1: None (mặc định) → xóa cache cũ, tính lại qua _get_boolean_changes và lưu cache; P2: True / False (khác None) → lưu thẳng vào cache, không tính lại | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-372-BB-01` | Phân hoạch | event: P1; value: P1 (None) | Stub invalidate_cached_schedule_changes và _get_boolean_changes trả về True | update_unreleased_schedule_changes(event, value=None) | Gọi invalidate_cached_schedule_changes(event.wip_schedule), _get_boolean_changes(event.wip_schedule) và event.cache.set("has_unreleased_schedule_changes", True, 86400) | Đúng như kết quả mong đợi | **Pass** |
| `V2-372-BB-02` | Phân hoạch | event: P1; value: P2 (True) | Stub invalidate_cached_schedule_changes và _get_boolean_changes | update_unreleased_schedule_changes(event, value=True) | Không gọi 2 hàm tính lại; gọi event.cache.set("has_unreleased_schedule_changes", True, 86400) | Đúng như kết quả mong đợi | **Pass** |
| `V2-372-BB-03` | Phân hoạch | event: P1; value: P2 (False) | Stub invalidate_cached_schedule_changes và _get_boolean_changes | update_unreleased_schedule_changes(event, value=False) | Không gọi 2 hàm tính lại (lưu ý False is not None); gọi event.cache.set("has_unreleased_schedule_changes", False, 86400) | Đúng như kết quả mong đợi | **Pass** |
| `V2-372-BB-04` | Phân hoạch | event: P2 (None); value: P2 (True) | — | update_unreleased_schedule_changes(None, value=True) | Ném AttributeError | Đúng như kết quả mong đợi | **Pass** |
