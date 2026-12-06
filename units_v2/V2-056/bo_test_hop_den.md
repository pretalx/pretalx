# Kiểm thử Hộp đen hợp nhất — V2-056 (`EventPluginSignal.send`)

- **File nguồn:** `src/pretalx/common/signals.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_056_EventPluginSignal_send.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số receiver đang hoạt động | Số lượng phần tử (bước nhảy 1) | 1 receiver | 0, 1, 2 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Đối tượng gửi (sender), Danh sách receiver đã kết nối (self.receivers), Bộ nhớ đệm receiver (sender_receivers_cache), Bộ nhớ đệm ứng dụng (app_cache), Trạng thái hoạt động receiver (_is_active).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Đối tượng gửi (sender) | P1: thực thể Event; P2: None | P3: đối tượng không phải Event → ValueError |
| Danh sách receiver đã kết nối (self.receivers) | P1: có receiver; P2: rỗng → trả về [] | — |
| Bộ nhớ đệm receiver (sender_receivers_cache) | P1: bình thường; P2: NO_RECEIVERS → trả về [] | — |
| Bộ nhớ đệm ứng dụng (app_cache) | P1: đã có dữ liệu; P2: rỗng → gọi _populate_app_cache() | — |
| Trạng thái hoạt động receiver (_is_active) | P1: True → gọi và thu kết quả; P2: False → bỏ qua | — |
| Số receiver đang hoạt động | P1: 0 receiver; P2: 1 receiver; P3: ≥ 2 receiver | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-056-BB-01` | Phân hoạch | sender: P2; self.receivers: P1; app_cache: P2; _is_active: P2 | app_cache rỗng; chỉ 1 receiver plugin 'pretalx_pages.signals.r2' | signal.send(sender=None) | _populate_app_cache được gọi 1 lần trước khi duyệt receiver; r2 không được gọi; trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-056-BB-02` | Phân hoạch | sender: P3 | signal có receiver | signal.send(sender='abc') | ValueError 'Sender needs to be an event.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-056-BB-03` | Phân hoạch | self.receivers: P2 | signal mới không có receiver | signal.send(sender=event) | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-056-BB-04` | Biên | Số receiver đang hoạt động = 0 | 1 receiver plugin X, event.plugin_list=[] | signal.send(sender=event) | Trả về []; receiver không được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-056-BB-05` | Cận biên | sender: P1; self.receivers: P1; app_cache: P1; _is_active: P1; Số receiver đang hoạt động = 1 | app_cache đã có; receiver core 'pretalx.common.r1' trả 'a' | signal.send(sender=event, foo=1) | Trả về [(r1,'a')]; r1 được gọi với signal=signal, sender=event, foo=1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-056-BB-06` | Cận biên | Số receiver đang hoạt động = 2 | receiver 'pretalx.common.z.recv' và 'pretalx.common.a.recv' (đều thuộc CORE_MODULES) | signal.send(sender=event) | Kết quả 2 phần tử sắp theo (module, tên): 'pretalx.common.a' trước 'pretalx.common.z' | Đúng như kết quả mong đợi | **Pass** |
