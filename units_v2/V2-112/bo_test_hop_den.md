# Bộ kiểm thử Hộp đen hợp nhất — V2-112 (`Event.named_plugin_locales`)

- **File nguồn:** `src/pretalx/event/models/event.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_112_Event_named_plugin_locales.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `register_locales.send(sender=self)` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số receiver: 0 (biên), 1, 2 (cận biên); số phần tử `locales`: 0 (biên), 1, 2 (cận biên).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `Phần tử locale trong locales`, `self.named_locales`, `Phần tử `locale` trong `locales``.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `register_locales.send(sender=self)` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: không có receiver ([]); P2: receiver trả về locales rỗng; P3: receiver trả về locales không rỗng | — | số receiver: 0 (biên), 1, 2 (cận biên); số phần tử `locales`: 0 (biên), 1, 2 (cận biên) |
| `Phần tử locale trong locales` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: tuple(code; name); P2: str có trong LANGUAGE_NAMES; P3: str có trong self.named_locales; P4: str không có trong cả hai (fallback) | — | không có biên |
| `self.named_locales` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: rỗng []; P2: chứa ánh xạ ghi đè/bổ sung | — | Không có biên số – chỉ phân hoạch |
| `Phần tử `locale` trong `locales`` | str / độ dài (int) | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-112-BB-01` | Phân hoạch | register_locales: P1 ([]); named_locales: P1 | register_locales.send trả về [] | Event.named_plugin_locales.func(ev) | Trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-112-BB-02` | Phân hoạch | register_locales: P2 (locales=[]) | 1 receiver trả về [] | Event.named_plugin_locales.func(ev) | Trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-112-BB-03` | Phân hoạch | locale: P1 (tuple) | 1 receiver trả về [('tlh', 'Klingon')] | Event.named_plugin_locales.func(ev) | Trả về {'tlh': 'Klingon'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-112-BB-04` | Phân hoạch | locale: P2 (str trong LANGUAGE_NAMES) | named_locales=[], receiver trả về ['en'] | Event.named_plugin_locales.func(ev) | Trả về {'en': LANGUAGE_NAMES['en']} | Đúng như kết quả mong đợi | **Pass** |
| `V2-112-BB-05` | Phân hoạch | locale: P3 (str ghi đè bởi named_locales) | named_locales=[('en', 'Custom English')], receiver trả về ['en'] | Event.named_plugin_locales.func(ev) | Trả về {'en': 'Custom English'} và không thay đổi LANGUAGE_NAMES gốc | Đúng như kết quả mong đợi | **Pass** |
| `V2-112-BB-06` | Phân hoạch | locale: P4 (str không xác định) | named_locales=[], receiver trả về ['xx-unknown'] | Event.named_plugin_locales.func(ev) | Trả về {'xx-unknown': 'xx-unknown'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-112-BVA-01` | Biên | len(receivers) = 0 | register_locales.send trả về [] | Event.named_plugin_locales.func(ev) | Vòng ngoài 0 lần; trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-112-BVA-02` | Cận biên | len(receivers) = 1, len(locales) = 0 | [(r1, [])] | Event.named_plugin_locales.func(ev) | Vòng ngoài 1 lần, vòng trong 0 lần; trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-112-BVA-03` | Cận biên | len(receivers) = 1, len(locales) = 1 | [(r1, [('tlh', 'Klingon')])] | Event.named_plugin_locales.func(ev) | Trả về {'tlh': 'Klingon'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-112-BVA-04` | Cận biên | len(receivers) = 2, mỗi receiver có 2 phần tử | [(r1, [('a', 'A'), 'zz']), (r2, [('b', 'B'), 'yy'])] | Event.named_plugin_locales.func(ev) | Trả về {'a': 'A', 'zz': 'zz', 'b': 'B', 'yy': 'yy'} | Đúng như kết quả mong đợi | **Pass** |
