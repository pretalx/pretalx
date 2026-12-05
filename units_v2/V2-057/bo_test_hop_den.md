# Bộ kiểm thử Hộp đen hợp nhất — V2-057 (`EventPluginSignal.send_robust`)

- **File nguồn:** `src/pretalx/common/signals.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_057_EventPluginSignal_send_robust.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - ``self.receivers` & `sender_receivers_cache`` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số lượng live receiver: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `sender`, `self.receivers & sender_receivers_cache`, `app_cache`, `Trạng thái receiver (_is_active & kết quả)`, `Trạng thái receiver (`_is_active` & kết quả)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `sender` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: thực thể Event; P2: None | P3: đối tượng khác không phải Event (vd "not-event") → ValueError | Không có biên số – chỉ phân hoạch |
| `self.receivers & sender_receivers_cache` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: receivers rỗng hoặc cache là NO_RECEIVERS → []; P2: có receiver | — | Không có biên số – chỉ phân hoạch |
| `app_cache` | int / miền có thứ tự | Norm (mặc định hợp lệ) | P1: rỗng → gọi _populate_app_cache(); P2: đã có dữ liệu → không gọi lại | — | Không có biên số – chỉ phân hoạch |
| `Trạng thái receiver (_is_active & kết quả)` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: active, trả giá trị bình thường; P2: active, ném Exception (trả về (receiver, err)); P3: inactive (bỏ qua) | — | — |
| ``self.receivers` & `sender_receivers_cache`` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | số lượng live receiver: 0, 1, 2 |
| `Trạng thái receiver (`_is_active` & kết quả)` | int / miền có thứ tự | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-057-BB-01` | Phân hoạch | sender: P3 | — | sender="not-an-event" | Ném ValueError("Sender needs to be an event.") | Đúng như kết quả mong đợi | **Pass** |
| `V2-057-BB-02` | Phân hoạch | sender: P1; receivers: P1 | self.receivers=[] | sender=event | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-057-BB-03` | Phân hoạch | sender: P1; receivers: P1 (NO_RECEIVERS) | self.receivers=[r], cache[event] is NO_RECEIVERS | sender=event | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-057-BB-04` | Phân hoạch | sender: P1; app_cache: P1; receiver: P1+P2+P3 | app_cache={}, 3 receiver: active OK (b_fn), active raise (a_fn), inactive (c_fn) | sender=event, x=1 | Gọi _populate_app_cache(), trả về [(a_fn, RuntimeError), (b_fn, "ok")] (sắp xếp theo module, tên; bỏ qua c_fn) | Đúng như kết quả mong đợi | **Pass** |
| `V2-057-BB-05` | Phân hoạch | sender: P2 (None); app_cache: P2 | app_cache={"k": "v"}, 1 receiver active | sender=None | Không gọi _populate_app_cache(), trả về [(r, "res")] | Đúng như kết quả mong đợi | **Pass** |
| `V2-057-BB-06` | Biên | get_live_receivers(sender) có 0 phần tử ([]) | receivers=[object()], app_cache={"a": 1} | sender=event | Trả về [] (vòng lặp 0 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-057-BB-07` | Cận biên | get_live_receivers(sender) có 1 phần tử | 1 receiver active r1 | sender=event | Trả về [(r1, "v1")] (vòng lặp 1 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-057-BB-08` | Cận biên | get_live_receivers(sender) có 2 phần tử | 2 receiver active r_b, r_a | sender=event | Trả về [(r_a, "va"), (r_b, "vb")] (vòng lặp 2 lần, đã sort) | Đúng như kết quả mong đợi | **Pass** |
