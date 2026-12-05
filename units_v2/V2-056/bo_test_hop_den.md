# Bộ kiểm thử Hộp đen hợp nhất — V2-056 (`EventPluginSignal.send`)

- **File nguồn:** `src/pretalx/common/signals.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_056_EventPluginSignal_send.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `_is_active từng receiver` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số receiver hoạt động: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `sender`, `self.receivers / cache`, `app_cache`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `sender` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: Event; P2: None | P3: đối tượng không phải Event → ValueError | Không có biên số – chỉ phân hoạch |
| `self.receivers / cache` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: có receiver | P2: không receiver hoặc cache NO_RECEIVERS → [] | Không có biên số – chỉ phân hoạch |
| `app_cache` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: đã có; P2: rỗng → _populate_app_cache() | - | Không có biên số – chỉ phân hoạch |
| `_is_active từng receiver` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: True → gọi và thu kết quả; P2: False → bỏ | - | số receiver hoạt động: 0, 1, 2 |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U134-BB-01` | Phân hoạch | sender: P2; self.receivers / cache: P1; app_cache: P2; _is_active từng receiver: P2 | app_cache rỗng; chỉ 1 receiver plugin 'pretalx_pages.signals.r2' | signal.send(sender=None) | _populate_app_cache được gọi 1 lần trước khi duyệt receiver; r2 không được gọi; trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `U134-BB-02` | Phân hoạch | sender: P3 | signal có receiver | signal.send(sender='abc') | ValueError 'Sender needs to be an event.' | Đúng như kết quả mong đợi | **Pass** |
| `U134-BB-03` | Phân hoạch | self.receivers / cache: P2 | signal mới không có receiver | signal.send(sender=event) | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `U134-BB-04` | Biên | _is_active từng receiver: số receiver hoạt động 0 | 1 receiver plugin X, event.plugin_list=[] | signal.send(sender=event) | Trả về []; receiver không được gọi | Đúng như kết quả mong đợi | **Pass** |
| `U134-BB-05` | Cận biên | sender: P1; self.receivers / cache: P1; app_cache: P1; _is_active từng receiver: P1 / số receiver hoạt động 1 | app_cache đã có; receiver core 'pretalx.common.r1' trả 'a' | signal.send(sender=event, foo=1) | Trả về [(r1,'a')]; r1 được gọi với signal=signal, sender=event, foo=1 | Đúng như kết quả mong đợi | **Pass** |
| `U134-BB-06` | Cận biên | _is_active từng receiver: số receiver hoạt động 2 | receiver 'pretalx.common.z.recv' và 'pretalx.common.a.recv' (đều thuộc CORE_MODULES) | signal.send(sender=event) | Kết quả 2 phần tử sắp theo (module, tên): 'pretalx.common.a' trước 'pretalx.common.z' | Đúng như kết quả mong đợi | **Pass** |
