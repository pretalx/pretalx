# Bộ kiểm thử Hộp đen hợp nhất — V2-313 (`OutboxMailTable.value_to_recipients`)

- **File nguồn:** `src/pretalx/orga/tables/mail.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_313_OutboxMailTable_value_to_recipients.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `record.to_speakers.all()` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số lượng speaker: 0 (biên rỗng), 1 (cận biên), 2 (nhiều phần tử).
  - `record.to` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài `len(record.to)`: 0 (`""`), 1 (`"a"`).

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `record.to_speakers.all()` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng ([]); P2: không rỗng (≥ 1 speaker) | không có | số lượng speaker: 0 (biên rỗng), 1 (cận biên), 2 (nhiều phần tử) |
| `record.to` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng ("", None) → không nối thêm; P2: chuỗi không rỗng → nối thêm vào cuối danh sách | không có | độ dài `len(record.to)`: 0 (`""`), 1 (`"a"`) |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-313-BB-01` | Phân hoạch | to_speakers: P2; record.to: P2 | to_speakers=[Alice, Bob], record.to="cc@example.com" | value_to_recipients(record) | Trả về ["Alice", "Bob", "cc@example.com"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-313-BB-02` | Phân hoạch | to_speakers: P2; record.to: P1 ("") | to_speakers=[Alice], record.to="" | value_to_recipients(record) | Trả về ["Alice"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-313-BB-03` | Phân hoạch | to_speakers: P1 ([]); record.to: P2 | to_speakers=[], record.to="only@example.com" | value_to_recipients(record) | Trả về ["only@example.com"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-313-BB-04` | Phân hoạch | to_speakers: P1 ([]); record.to: P1 (None) | to_speakers=[], record.to=None | value_to_recipients(record) | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-313-BB-05` | Biên | len(to_speakers) = 0, len(record.to) = 0 ("") | to_speakers=[], record.to="" | value_to_recipients(record) | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-313-BB-06` | Cận biên | len(to_speakers) = 1, len(record.to) = 0 ("") | to_speakers=[Alice], record.to="" | value_to_recipients(record) | Trả về ["Alice"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-313-BB-07` | Cận biên | len(to_speakers) = 0, len(record.to) = 1 ("a") | to_speakers=[], record.to="a" | value_to_recipients(record) | Trả về ["a"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-313-BB-08` | Cận biên | len(to_speakers) = 2, len(record.to) = 1 ("a") | to_speakers=[Alice, Bob], record.to="a" | value_to_recipients(record) | Trả về ["Alice", "Bob", "a"] | Đúng như kết quả mong đợi | **Pass** |
