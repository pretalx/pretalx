# Kiểm thử Hộp đen hợp nhất — V2-295 (`Team.events`)

- **File nguồn:** `src/pretalx/event/models/organiser.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_295_Team_events.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.all_events | P1: True → trả về self.organiser.events.all(); P2: False → trả về self.limit_events.all() | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-295-BB-01` | Phân hoạch | self.all_events: P1 | team.all_events = True; team.organiser.events.all() trả về org_qs; team.limit_events.all() trả về lim_qs | Team.events.func(team) | Trả về org_qs; organiser.events.all() được gọi 1 lần; limit_events.all() không được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-295-BB-02` | Phân hoạch | self.all_events: P2 | team.all_events = False; team.organiser.events.all() trả về org_qs; team.limit_events.all() trả về lim_qs | Team.events.func(team) | Trả về lim_qs; limit_events.all() được gọi 1 lần; organiser.events.all() không được gọi | Đúng như kết quả mong đợi | **Pass** |
