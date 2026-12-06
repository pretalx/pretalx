# Kiểm thử Hộp đen hợp nhất — V2-042 (`ScheduleView.get`)

- **File nguồn:** `src/pretalx/agenda/views/schedule.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_042_ScheduleView_get.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Accept header | P1: thiếu/rỗng; P2: '*/*' (có space); P3: chứa text/html hoặc */* kèm khác; P4: text/plain; P5: application/xml\|text/xml; P6: application/json; P7: loại khác (image/png) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-042-BB-01` | Phân hoạch | Accept header: P1 | event có schedule công khai | GET không header Accept | Trả về get_text(): response text/plain (lịch ASCII) | Đúng như kết quả mong đợi | **Pass** |
| `V2-042-BB-02` | Phân hoạch | Accept header: P2 | như trên | Accept=' */* ' | Trả về get_text() (strip khớp '*/*') | Đúng như kết quả mong đợi | **Pass** |
| `V2-042-BB-03` | Phân hoạch | Accept header: P3 | như trên | Accept='text/html,application/xhtml+xml' | Gọi super().get(): HTML 200 render template schedule | Đúng như kết quả mong đợi | **Pass** |
| `V2-042-BB-04` | Phân hoạch | Accept header: P4 | như trên | Accept='text/plain' | Trả về get_text() | Đúng như kết quả mong đợi | **Pass** |
| `V2-042-BB-05` | Phân hoạch | Accept header: P5 | như trên | Accept='application/xml' | HttpResponseRedirect status 303, Location = event.urls.frab_xml.full() | Đúng như kết quả mong đợi | **Pass** |
| `V2-042-BB-06` | Phân hoạch | Accept header: P6 | như trên | Accept='application/json' | Redirect 303 tới event.urls.frab_json.full() | Đúng như kết quả mong đợi | **Pass** |
| `V2-042-BB-07` | Phân hoạch | Accept header: P7 | như trên | Accept='image/png' | Rơi về super().get(): HTML 200 | Đúng như kết quả mong đợi | **Pass** |
