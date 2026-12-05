# Kiểm thử Hộp đen hợp nhất — V2-057 (`EventPluginSignal.send_robust`)

- **File nguồn:** `src/pretalx/common/signals.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_057_EventPluginSignal_send_robust.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Sender | P1: thực thể Event; P2: None | P3: đối tượng khác không phải Event (vd "not-event") → ValueError |
| Self.receivers & sender_receivers_cache | P1: receivers rỗng hoặc cache là NO_RECEIVERS → []; P2: có receiver | — |
| App_cache | P1: rỗng → gọi _populate_app_cache(); P2: đã có dữ liệu → không gọi lại | — |
| Trạng thái receiver (_is_active & kết quả) | P1: active, trả giá trị bình thường; P2: active, ném Exception (trả về (receiver, err)); P3: inactive (bỏ qua) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-057-BB-01` | Phân hoạch | sender: P3 | — | sender="not-an-event" | Ném ValueError("Sender needs to be an event.") | Đúng như kết quả mong đợi | **Pass** |
| `V2-057-BB-02` | Phân hoạch | sender: P1; receivers: P1 | self.receivers=[] | sender=event | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-057-BB-03` | Phân hoạch | sender: P1; receivers: P1 (NO_RECEIVERS) | self.receivers=[r], cache[event] is NO_RECEIVERS | sender=event | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-057-BB-04` | Phân hoạch | sender: P1; app_cache: P1; receiver: P1+P2+P3 | app_cache={}, 3 receiver: active OK (b_fn), active raise (a_fn), inactive (c_fn) | sender=event, x=1 | Gọi _populate_app_cache(), trả về [(a_fn, RuntimeError), (b_fn, "ok")] (sắp xếp theo module, tên; bỏ qua c_fn) | Đúng như kết quả mong đợi | **Pass** |
| `V2-057-BB-05` | Phân hoạch | sender: P2 (None); app_cache: P2 | app_cache={"k": "v"}, 1 receiver active | sender=None | Không gọi _populate_app_cache(), trả về [(r, "res")] | Đúng như kết quả mong đợi | **Pass** |
| `V2-057-BB-06` | Biên | get_live_receivers(sender) có 0 phần tử ([]) | receivers=[object()], app_cache={"a": 1} | sender=event | Trả về [] (vòng lặp 0 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-057-BB-07` | Cận biên | get_live_receivers(sender) có 1 phần tử | 1 receiver active r1 | sender=event | Trả về [(r1, "v1")] (vòng lặp 1 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-057-BB-08` | Cận biên | get_live_receivers(sender) có 2 phần tử | 2 receiver active r_b, r_a | sender=event | Trả về [(r_a, "va"), (r_b, "vb")] (vòng lặp 2 lần, đã sort) | Đúng như kết quả mong đợi | **Pass** |
