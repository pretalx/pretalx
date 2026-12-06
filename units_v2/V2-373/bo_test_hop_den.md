# Kiểm thử Hộp đen hợp nhất — V2-373 (`get_full_notifications`)

- **File nguồn:** `src/pretalx/schedule/domain/notifications.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_373_get_full_notifications.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Event.current_schedule | P1: có | P2: None |
| Speaker | P1: speaker có talk; P2: speaker không có talk trong lịch hiện tại | P3: None |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-373-BB-01` | Phân hoạch | current: P1; speaker: P1 | current_schedule có slot A (sp), slot B (người khác) | get_full_notifications(sp, event) | create = queryset chỉ chứa slot A; update == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-373-BB-02` | Phân hoạch | current: P1; speaker: P2 | sp chỉ có talk ở WIP | get_full_notifications(sp, event) | create rỗng; update [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-373-BB-03` | Phân hoạch | current: P2 | Event chưa release | get_full_notifications(sp, event) | {'create': [], 'update': []} | Đúng như kết quả mong đợi | **Pass** |
| `V2-373-BB-04` | Phân hoạch | speaker: P3 | Event đã release | get_full_notifications(None, event) | {'create': [], 'update': []} | Đúng như kết quả mong đợi | **Pass** |
