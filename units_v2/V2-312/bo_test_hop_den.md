# Kiểm thử Hộp đen hợp nhất — V2-312 (`TrackTable.__init__`)

- **File nguồn:** `src/pretalx/orga/tables/cfp.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_312_TrackTable___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Event.get_feature_flag('attendee_signup') | P1: True -> không thêm exclude; P2: False -> thêm 'attendee_signup_required' | — |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-312-BB-01` | Phân hoạch | event.get_feature_flag('attendee_signup'): P1 | event feature_flags attendee_signup=True; trước đó đã tạo 1 TrackTable với flag False | TrackTable(data=qs, event=event, user=orga) | 'attendee_signup_required' không có trong table.exclude (Meta.exclude của lớp không bị mutate); table.exclude là list | Đúng như kết quả mong đợi | **Pass** |
| `V2-312-BB-02` | Phân hoạch | event.get_feature_flag('attendee_signup'): P2 | attendee_signup=False | TrackTable(data=qs, event=event, user=orga) | 'attendee_signup_required' có trong table.exclude | Đúng như kết quả mong đợi | **Pass** |
