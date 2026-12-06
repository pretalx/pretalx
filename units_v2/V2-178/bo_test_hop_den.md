# Kiểm thử Hộp đen hợp nhất — V2-178 (`EventDashboardView.get_plugin_tiles`)

- **File nguồn:** `src/pretalx/orga/views/dashboard.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_178_EventDashboardView_get_plugin_tiles.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số phản hồi plugin (dashboard_tile.send_robust) | Số lượng phần tử (bước nhảy 1) | 3 phản hồi | 0 (không thể < 0), 1, 2 |
| Số tile trong phản hồi dạng danh sách | Số lượng phần tử (bước nhảy 1) | 2 tile | 0 (không thể < 0), 1 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Sự kiện hiện tại (self.request.event), Kiểu dữ liệu mỗi phản hồi plugin.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Sự kiện hiện tại (self.request.event) | P1: Đối tượng sự kiện hiện tại truyền làm sender cho signal | — |
| Số phản hồi plugin (dashboard_tile.send_robust) | P1: Không có phản hồi (0 phần tử); P2: Có từ 1 phản hồi trở lên | — |
| Kiểu dữ liệu mỗi phản hồi plugin | P1: Dạng danh sách (list); P2: Không phải danh sách (vd dict); P3: Hỗn hợp cả dạng danh sách và không phải danh sách | — |
| Số tile trong phản hồi dạng danh sách | P1: Danh sách rỗng (0 phần tử); P2: Danh sách có từ 1 phần tử trở lên | — |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-178-BB-01` | Phân hoạch yếu | responses: P1 (rỗng) | self.request.event = ev | send_robust trả về [] | Trả về [], gọi send_robust(sender=ev) | Đúng như kết quả mong đợi | **Pass** |
| `V2-178-BB-02` | Phân hoạch yếu | responses: P2 (list) | self.request.event = ev | send_robust trả về [("r1", [{"a": 1}, {"b": 2}])] | Trả về [{"a": 1}, {"b": 2}] | Đúng như kết quả mong đợi | **Pass** |
| `V2-178-BB-03` | Phân hoạch yếu | responses: P3 (non-list) | self.request.event = ev | send_robust trả về [("r1", {"a": 1})] | Trả về [{"a": 1}] | Đúng như kết quả mong đợi | **Pass** |
| `V2-178-BB-04` | Phân hoạch yếu | responses: P4 (hỗn hợp) | self.request.event = ev | send_robust trả về [("r1", [{"a": 1}, {"b": 2}]), ("r2", {"c": 3})] | Trả về [{"a": 1}, {"b": 2}, {"c": 3}] | Đúng như kết quả mong đợi | **Pass** |
| `V2-178-BB-05` | Biên | số receiver = 0 (min=0) | self.request.event = ev | send_robust trả về [] | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-178-BB-06` | Cận biên | số receiver = 1 (min+1), response là list rỗng (len=0) | self.request.event = ev | send_robust trả về [("r1", [])] | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-178-BB-07` | Cận biên | số receiver = 1 (min+1), response là list 1 phần tử (len=1) | self.request.event = ev | send_robust trả về [("r1", [{"t": 1}])] | Trả về [{"t": 1}] | Đúng như kết quả mong đợi | **Pass** |
| `V2-178-BB-08` | Cận biên | số receiver = 2 (min+2) | self.request.event = ev | send_robust trả về [("r1", {"t": 1}), ("r2", [{"t": 2}])] | Trả về [{"t": 1}, {"t": 2}] | Đúng như kết quả mong đợi | **Pass** |
