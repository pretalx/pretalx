# Kiểm thử Hộp đen hợp nhất — V2-202 (`ScheduleFeed.get_object`)

- **File nguồn:** `src/pretalx/agenda/views/feed.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_202_ScheduleFeed_get_object.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.user.has_perm('schedule.list_schedule', request.event) | P1: True (có quyền xem lịch) → trả về request.event | P2: False (không có quyền xem lịch) → ném Http404 |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-202-BB-01` | Phân hoạch | has_perm: P1 (True) | request.user.has_perm trả về True | ScheduleFeed.get_object(feed, request) | Trả về đúng đối tượng request.event | Đúng như kết quả mong đợi | **Pass** |
| `V2-202-BB-02` | Phân hoạch | has_perm: P2 (False) | request.user.has_perm trả về False | ScheduleFeed.get_object(feed, request) | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |
