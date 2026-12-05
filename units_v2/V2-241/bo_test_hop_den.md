# Kiểm thử Hộp đen hợp nhất — V2-241 (`AvailabilitiesField.__init__`)

- **File nguồn:** `src/pretalx/common/forms/fields.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_241_AvailabilitiesField___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Event | P1: đối tượng truthy; P2: None | không có |
| Instance | P1: đối tượng truthy; P2: None | không có |
| Tham số bổ sung['initial'] | P1: không truyền (tự serialize nếu đủ event & instance); P2: có truyền sẵn (giữ nguyên) | không có |
| Tham số bổ sung['help_text'] | P1: không truyền (mặc định default_help_text); P2: truyền chuỗi tùy chỉnh (giữ nguyên) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-241-BB-01` | Phân hoạch | event: P1; instance: P1; initial: P1; help_text: P1 | _serialize trả về '{"availabilities": []}' | AvailabilitiesField(event=ev, instance=inst, resolution='15m') | Gọi _serialize(ev, inst) gán vào initial, help_text == default_help_text, added_help_text == default_help_text, lưu event/instance/resolution | Đúng như kết quả mong đợi | **Pass** |
| `V2-241-BB-02` | Phân hoạch | event: P1; instance: P1; initial: P2; help_text: P2 | Truyền sẵn initial='custom', help_text='My help' | AvailabilitiesField(event=ev, instance=inst, initial='custom', help_text='My help') | Không gọi _serialize, giữ initial == 'custom' và help_text == 'My help' | Đúng như kết quả mong đợi | **Pass** |
| `V2-241-BB-03` | Phân hoạch | event: P2 (None); instance: P1; initial: P1 | event=None | AvailabilitiesField(event=None, instance=inst) | Không gọi _serialize, initial là None | Đúng như kết quả mong đợi | **Pass** |
| `V2-241-BB-04` | Phân hoạch | event: P1; instance: P2 (None); initial: P1 | instance=None | AvailabilitiesField(event=ev, instance=None) | Không gọi _serialize, initial là None | Đúng như kết quả mong đợi | **Pass** |
