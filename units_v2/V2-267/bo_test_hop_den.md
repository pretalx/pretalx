# Bộ kiểm thử Hộp đen hợp nhất — V2-267 (`resolve_choices`)

- **File nguồn:** `src/pretalx/common/templatetags/history.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_267_resolve_choices.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `value` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `len(value)` khi là `list`/`tuple`: 0 (biên dưới), 1 (cận biên dưới), 2 (có dấu `", "`).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `choices`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `choices` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: dict có khóa khớp với giá trị đầu vào; P2: dict rỗng hoặc không có khóa khớp → giữ nguyên giá trị gốc | không có | Không có biên số – chỉ phân hoạch |
| `value` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: list hoặc tuple gồm các phần tử có/không khớp choices → chuỗi nối bởi ", "; P2: giá trị đơn khớp choices → nhãn tương ứng; P3: giá trị đơn không khớp choices → chính value | không có | `len(value)` khi là `list`/`tuple`: 0 (biên dưới), 1 (cận biên dưới), 2 (có dấu `", "`) |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-267-BB-01` | Phân hoạch | choices: P1; value: P1 (list) | choices={"a": "Alpha", "b": "Beta"} | resolve_choices(choices, ["a", "x", "b"]) | "Alpha, x, Beta" | Đúng như kết quả mong đợi | **Pass** |
| `V2-267-BB-02` | Phân hoạch | choices: P1; value: P1 (tuple) | choices={1: "One", 2: "Two"} | resolve_choices(choices, (1, 2)) | "One, Two" | Đúng như kết quả mong đợi | **Pass** |
| `V2-267-BB-03` | Phân hoạch | choices: P1; value: P2 | choices={"open": "Open"} | resolve_choices(choices, "open") | "Open" | Đúng như kết quả mong đợi | **Pass** |
| `V2-267-BB-04` | Phân hoạch | choices: P2; value: P3 | choices={"open": "Open"} | resolve_choices(choices, "closed") | "closed" | Đúng như kết quả mong đợi | **Pass** |
| `V2-267-BB-05` | Phân hoạch | choices: P2; value: P3 (None) | choices={} | resolve_choices(choices, None) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-267-BB-06` | Biên | len(value) = 0 (list rỗng) | choices={"a": "A"} | resolve_choices(choices, []) | "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-267-BB-07` | Cận biên | len(value) = 1 (1 phần tử, không có dấu phẩy) | choices={"a": "A"} | resolve_choices(choices, ["a"]) | "A" | Đúng như kết quả mong đợi | **Pass** |
| `V2-267-BB-08` | Cận biên | len(value) = 2 (2 phần tử, có dấu ", ") | choices={"a": "A", "b": "B"} | resolve_choices(choices, ["a", "b"]) | "A, B" | Đúng như kết quả mong đợi | **Pass** |
