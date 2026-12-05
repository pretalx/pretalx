# Bộ kiểm thử Hộp đen hợp nhất — V2-306 (`WriteSessionMailForm.speaker_only_recipients`)

- **File nguồn:** `src/pretalx/mail/interfaces/forms/compose.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_306_WriteSessionMailForm_speaker_only_recipients.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `cleaned_data["speakers"]` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `len(speakers)`: 0 (biên rỗng), 1 (cận biên).
  - `cleaned_data["submissions"]` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `len(submissions)`: 0 (biên rỗng), 1 (cận biên).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.cleaned_data`, `self.has_filters`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.cleaned_data` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: không tồn tại / None / {} → False; P2: dict hợp lệ có dữ liệu | không có | Không có biên số – chỉ phân hoạch |
| `cleaned_data["speakers"]` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng / thiếu khóa → False; P2: không rỗng (≥ 1 speaker) → kiểm tra tiếp submission recipients | không có | `len(speakers)`: 0 (biên rỗng), 1 (cận biên) |
| `cleaned_data["submissions"]` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng / thiếu khóa; P2: không rỗng (≥ 1 submission) → False | không có | `len(submissions)`: 0 (biên rỗng), 1 (cận biên) |
| `self.has_filters` | bool | Norm (mặc định hợp lệ) | P1: False; P2: True → False | không có | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-306-BB-01` | Phân hoạch | cleaned_data: P1 (không có thuộc tính) | self không có cleaned_data, has_filters=False | form.speaker_only_recipients | Trả về False | Đúng như kết quả mong đợi | **Pass** |
| `V2-306-BB-02` | Phân hoạch | cleaned_data: P2; speakers: P1 (rỗng) | cleaned_data={"speakers": [], "submissions": []}, has_filters=False | form.speaker_only_recipients | Trả về False | Đúng như kết quả mong đợi | **Pass** |
| `V2-306-BB-03` | Phân hoạch | cleaned_data: P2; speakers: P2; submissions: P1; has_filters: P1 | cleaned_data={"speakers": ["s1"], "submissions": []}, has_filters=False | form.speaker_only_recipients | Trả về True | Đúng như kết quả mong đợi | **Pass** |
| `V2-306-BB-04` | Phân hoạch | cleaned_data: P2; speakers: P2; submissions: P2; has_filters: P1 | cleaned_data={"speakers": ["s1"], "submissions": ["sub1"]}, has_filters=False | form.speaker_only_recipients | Trả về False | Đúng như kết quả mong đợi | **Pass** |
| `V2-306-BB-05` | Phân hoạch | cleaned_data: P2; speakers: P2; submissions: P1; has_filters: P2 | cleaned_data={"speakers": ["s1"], "submissions": []}, has_filters=True | form.speaker_only_recipients | Trả về False | Đúng như kết quả mong đợi | **Pass** |
| `V2-306-BB-06` | Biên | len(speakers) = 0 (biên rỗng) | cleaned_data={"speakers": [], "submissions": []}, has_filters=False | form.speaker_only_recipients | Trả về False | Đúng như kết quả mong đợi | **Pass** |
| `V2-306-BB-07` | Cận biên | len(speakers) = 1, len(submissions) = 0 | cleaned_data={"speakers": ["s1"], "submissions": []}, has_filters=False | form.speaker_only_recipients | Trả về True | Đúng như kết quả mong đợi | **Pass** |
| `V2-306-BB-08` | Cận biên | len(speakers) = 1, len(submissions) = 1 | cleaned_data={"speakers": ["s1"], "submissions": ["sub1"]}, has_filters=False | form.speaker_only_recipients | Trả về False | Đúng như kết quả mong đợi | **Pass** |
