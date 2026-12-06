# Kiểm thử Hộp đen hợp nhất — V2-205 (`ScheduleNoJsView.get_schedule_data`)

- **File nguồn:** `src/pretalx/agenda/views/schedule.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_205_ScheduleNoJsView_get_schedule_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số ngày lịch trong dữ liệu (ScheduleData.data) | Số lượng phần tử (bước nhảy 1) | 3 ngày | 0, 1 (không thể < 0); lặp 2 ngày |

*Các biến còn lại chỉ là trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Phiên bản lịch (schedule.version).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Phiên bản lịch (schedule.version) | P1: đã phát hành (chuỗi khác rỗng, vd '1.0') → gọi ScheduleData với with_accepted=False; P2: chưa phát hành (None hoặc '') → gọi ScheduleData với with_accepted=True | không có |
| Danh sách ngày lịch (ScheduleData.data) | P1: danh sách rỗng [] → trả về {'data': []}; P2: có ≥ 1 ngày có khóa 'rooms' → bỏ 'rooms', gom và sắp xếp talks | P3: phần tử ngày thiếu khóa 'rooms' → ném KeyError |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-205-BB-01` | Phân hoạch | version: P1; data: P1 | schedule.version = '1.0', data = [] | ScheduleNoJsView.get_schedule_data(view) | {'data': []}, with_accepted=False | Đúng như kết quả mong đợi | **Pass** |
| `V2-205-BB-02` | Phân hoạch | version: P2; data: P2 | schedule.version = None, 1 ngày có 2 phòng | ScheduleNoJsView.get_schedule_data(view) | Xóa 'rooms', 'talks' được sắp xếp đúng, with_accepted=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-205-BB-03` | Phân hoạch | version: P1; data: P3 (Invalid) | 1 ngày thiếu khóa 'rooms' | ScheduleNoJsView.get_schedule_data(view) | Ném KeyError | Đúng như kết quả mong đợi | **Pass** |
| `V2-205-BB-04` | Biên | len(data) = 0 (min) | ScheduleData.data = [] | ScheduleNoJsView.get_schedule_data(view) | {'data': []} | Đúng như kết quả mong đợi | **Pass** |
| `V2-205-BB-05` | Cận biên | len(data) = 1 (min+1) | ScheduleData.data có 1 ngày 1 phòng rỗng | ScheduleNoJsView.get_schedule_data(view) | {'data': [{'index': 1, 'talks': []}]} | Đúng như kết quả mong đợi | **Pass** |
| `V2-205-BB-06` | Cận biên | len(data) = 2 (lặp nhiều lần) | ScheduleData.data có 2 ngày | ScheduleNoJsView.get_schedule_data(view) | Cả 2 ngày đều bỏ 'rooms' và có 'talks' đã sắp xếp | Đúng như kết quả mong đợi | **Pass** |
