# Kiểm thử Hộp đen hợp nhất — V2-040 (`User.get_events_with_any_permission`)

- **File nguồn:** `src/pretalx/person/models/user.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_040_User_get_events_with_any_permission.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số nhóm của người dùng (self.teams) | Số lượng phần tử (bước nhảy 1) | 2 nhóm | Mốc rỗng 0: 0, 1 (không thể < 0) |
| Số sự kiện của đơn vị tổ chức (organiser.events) | Số lượng phần tử (bước nhảy 1) | 2 sự kiện | Mốc rỗng 0: 0, 1 (không thể < 0) |
| Số sự kiện giới hạn của nhóm (limit_events) | Số lượng phần tử (bước nhảy 1) | 2 sự kiện | Mốc rỗng 0: 0, 1 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Quyền quản trị viên (is_administrator), Trạng thái nạp sẵn danh sách nhóm (_prefetched_objects_cache).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Quyền quản trị viên (is_administrator) | P1: Là quản trị viên (True) → trả về Event.objects.all(); P2: Không phải quản trị viên (False) | — |
| Trạng thái nạp sẵn danh sách nhóm (_prefetched_objects_cache) | P1: Đã nạp sẵn 'teams' → duyệt trong bộ nhớ; P2: Chưa nạp sẵn 'teams' → truy vấn DB Event.objects.filter(...) | — |
| Danh sách nhóm (self.teams) | P1: Rỗng; P2: Chứa nhóm truy cập toàn bộ sự kiện (all_events=True); P3: Chứa nhóm giới hạn sự kiện (all_events=False); P4: Nhiều nhóm có sự kiện trùng pk → khử trùng lặp | — |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-040-BB-01` | Phân hoạch | is_administrator: P1 | self.is_administrator = True | get_events_with_any_permission() | Trả về kết quả của Event.objects.all() | Đúng như kết quả mong đợi | **Pass** |
| `V2-040-BB-02` | Phân hoạch | is_administrator: P2; prefetch: P2 | Không có _prefetched_objects_cache | get_events_with_any_permission() | Trả về kết quả của Event.objects.filter(Q(...) \| Q(...)) | Đúng như kết quả mong đợi | **Pass** |
| `V2-040-BB-03` | Phân hoạch | is_administrator: P2; prefetch: P1; self.teams: P1 | _prefetched_objects_cache = {'teams': []}, teams = [] | get_events_with_any_permission() | list(result) == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-040-BB-04` | Phân hoạch | is_administrator: P2; prefetch: P1; self.teams: P2 | 1 team all_events=True với organiser.events = [ev1, ev2] | get_events_with_any_permission() | list(result) == [ev1, ev2] | Đúng như kết quả mong đợi | **Pass** |
| `V2-040-BB-05` | Phân hoạch | is_administrator: P2; prefetch: P1; self.teams: P3 | 1 team all_events=False với limit_events = [ev3] | get_events_with_any_permission() | list(result) == [ev3] | Đúng như kết quả mong đợi | **Pass** |
| `V2-040-BB-06` | Phân hoạch | is_administrator: P2; prefetch: P1; self.teams: P4 | 2 team: all_events=True ([ev1]) và all_events=False ([ev1, ev2]) | get_events_with_any_permission() | Khử trùng lặp theo pk, trả về [ev1, ev2] | Đúng như kết quả mong đợi | **Pass** |
| `V2-040-BB-07` | Biên | self.teams: 0 nhóm | _prefetched_objects_cache = {'teams': []}, teams = [] | get_events_with_any_permission() | list(result) == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-040-BB-08` | Biên | self.teams: 1 nhóm; organiser.events: 0 sự kiện | 1 team all_events=True, organiser.events = [] | get_events_with_any_permission() | list(result) == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-040-BB-09` | Cận biên | self.teams: 1 nhóm; organiser.events: 1 sự kiện | 1 team all_events=True, organiser.events = [ev1] | get_events_with_any_permission() | list(result) == [ev1] | Đúng như kết quả mong đợi | **Pass** |
| `V2-040-BB-10` | Biên | self.teams: 1 nhóm; limit_events: 0 sự kiện | 1 team all_events=False, limit_events = [] | get_events_with_any_permission() | list(result) == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-040-BB-11` | Cận biên | self.teams: 1 nhóm; limit_events: 1 sự kiện | 1 team all_events=False, limit_events = [ev1] | get_events_with_any_permission() | list(result) == [ev1] | Đúng như kết quả mong đợi | **Pass** |
