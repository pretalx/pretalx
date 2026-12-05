# Bộ kiểm thử Hộp đen hợp nhất — V2-100 (`get_option_count_help_text`)

- **File nguồn:** `src/pretalx/submission/validators/question.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_100_get_option_count_help_text.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `min_number` — Kiểu/bước: `int / miền có thứ tự (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: 0, 1, 2.
  - `max_number` — Kiểu/bước: `int / miền có thứ tự (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: max so với min: min-1, =min, min+1.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `text`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `min_number` | int / miền có thứ tự (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None/0; P2: >=1 | - | 0, 1, 2 |
| `max_number` | int / miền có thứ tự (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None/0; P2: >=1 | - | max so với min: min-1, =min, min+1 |
| `text` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: rỗng/None; P2: có nội dung | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U147-BB-01` | Phân hoạch | min_number: P1; max_number: P1; text: P2 | - | text='Pick', min=None, max=None | 'Pick' (giữ nguyên) | Đúng như kết quả mong đợi | **Pass** |
| `U147-BB-02` | Phân hoạch | min_number: P2; max_number: P2; text: P2 | - | text='Pick', min=2, max=4 | 'Pick Please select between 2 and 4 options.' | Đúng như kết quả mong đợi | **Pass** |
| `U147-BB-03` | Phân hoạch | min_number: P2; max_number: P1; text: P1 | - | text=None, min=1, max=None | 'Please select at least 1 options.' | Đúng như kết quả mong đợi | **Pass** |
| `U147-BB-04` | Phân hoạch | min_number: P1; max_number: P2; text: P1 | - | text='', min=0, max=4 | 'Please select at most 4 options.' | Đúng như kết quả mong đợi | **Pass** |
| `U147-BB-05` | Biên | max_number: =min (P2) | - | text='', min=2, max=2 | 'Please select exactly 2 options.' | Đúng như kết quả mong đợi | **Pass** |
| `U147-BB-06` | Cận biên | max_number: min+1 (P2) | - | text='Pick', min=2, max=3 | 'Pick Please select between 2 and 3 options.' | Đúng như kết quả mong đợi | **Pass** |
| `U147-BB-07` | Cận biên | max_number: min-1 (P2) | - | text='', min=3, max=2 | 'Please select between 3 and 2 options.' [NGHI LỖI: không kiểm tra min>max] | XFAIL (NGHI LỖI: không kiểm tra min>max) | **XFAIL** |
