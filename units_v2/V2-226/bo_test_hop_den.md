# Bộ kiểm thử Hộp đen hợp nhất — V2-226 (`RequestRequire.get_help_text`)

- **File nguồn:** `src/pretalx/cfp/forms.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_226_RequestRequire_get_help_text.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `min_length` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: 0, 1, 2.
  - `max_length` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `text`, `count_in`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `min_length` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None/0; P2: >0 | - | 0, 1, 2 |
| `max_length` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None/0; P2: >0 | - | 0, 1, 2 |
| `text` | str / độ dài (int) | Norm (mặc định hợp lệ) | P1: rỗng; P2: chuỗi | - | Không có biên số – chỉ phân hoạch |
| `count_in` | str / độ dài (int) | Norm (mặc định hợp lệ) | P1: 'chars'; P2: 'words' | P3: giá trị khác (KeyError) | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U182-BB-01` | Phân hoạch | min_length: P1; max_length: P1; text: P2; count_in: P1 | - | get_help_text('Hi', None, None, 'chars') | Trả về 'Hi' nguyên văn | Đúng như kết quả mong đợi | **Pass** |
| `U182-BB-02` | Phân hoạch | min_length: P2; max_length: P2; text: P2; count_in: P1 | - | get_help_text('Intro', 10, 20, 'chars') | 'Intro Please write between 10 and 20 characters.' | Đúng như kết quả mong đợi | **Pass** |
| `U182-BB-03` | Phân hoạch | min_length: P1; max_length: P2; text: P1; count_in: P2 | - | get_help_text('', None, 50, 'words') | 'Please write at most 50 words.' | Đúng như kết quả mong đợi | **Pass** |
| `U182-BB-04` | Phân hoạch | min_length: P2; max_length: P2; count_in: P3 | - | get_help_text('', 1, 2, 'lines') | Mong đợi ValueError có thông báo rõ [NGHI LỖI: ném KeyError 'minmaxlines' do tra dict trực tiếp] | XFAIL (NGHI LỖI: ném KeyError 'minmaxlines' do tra dict trực tiếp) | **XFAIL** |
| `U182-BB-05` | Biên | min_length: P1; max_length: P1 (biên min=0, max=0) | - | get_help_text('', 0, 0) | Trả về '' | Đúng như kết quả mong đợi | **Pass** |
| `U182-BB-06` | Cận biên | min_length: P2; max_length: P1 (cận biên min=1) | - | get_help_text('', 1, None, 'chars') | 'Please write at least 1 characters.' | Đúng như kết quả mong đợi | **Pass** |
| `U182-BB-07` | Cận biên | max_length: P2 (cận biên max=1) | - | get_help_text('', None, 1, 'chars') | 'Please write at most 1 characters.' | Đúng như kết quả mong đợi | **Pass** |
