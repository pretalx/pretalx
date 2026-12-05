# Bộ kiểm thử Hộp đen hợp nhất — V2-378 (`annotate_requires_signup`)

- **File nguồn:** `src/pretalx/submission/domain/queries/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_378_annotate_requires_signup.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `target` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài chuỗi `target`: 0 (`""`, biên dưới), 1 (`"s"`, cận biên).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `queryset.query.annotations`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `queryset.query.annotations` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: đã chứa "_annotated_requires_signup"; P2: chưa chứa "_annotated_requires_signup" | - | Không có biên số – chỉ phân hoạch |
| `target` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None hoặc "" (không tiền tố); P2: chuỗi không rỗng (vd. "submission") | - | độ dài chuỗi `target`: 0 (`""`, biên dưới), 1 (`"s"`, cận biên) |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-378-BB-01` | Phân hoạch | annotations: P1; target: P1 | queryset.query.annotations = {"_annotated_requires_signup": ...} | annotate_requires_signup(queryset, target=None) | Trả về nguyên queryset, không gọi queryset.annotate | Đúng như kết quả mong đợi | **Pass** |
| `V2-378-BB-02` | Phân hoạch | annotations: P2; target: P1 | queryset.query.annotations = {} | annotate_requires_signup(queryset, target=None) | Gọi queryset.annotate(_annotated_requires_signup=Case(...)) không tiền tố và trả về kết quả annotate | Đúng như kết quả mong đợi | **Pass** |
| `V2-378-BB-03` | Phân hoạch | annotations: P2; target: P2 | queryset.query.annotations = {} | annotate_requires_signup(queryset, target="submission") | Gọi queryset.annotate(_annotated_requires_signup=Case(...)) với tiền tố "submission__" cho cả 4 When và trả về kết quả annotate | Đúng như kết quả mong đợi | **Pass** |
| `V2-378-BB-04` | Biên | len(target) = 0 ("", biên dưới chuỗi rỗng) | queryset.query.annotations = {} | annotate_requires_signup(queryset, target="") | prefix = "", các khóa When không có tiền tố (attendee_signup_required, ...) | Đúng như kết quả mong đợi | **Pass** |
| `V2-378-BB-05` | Cận biên | len(target) = 1 ("s", min + 1) | queryset.query.annotations = {} | annotate_requires_signup(queryset, target="s") | prefix = "s__", các khóa When có tiền tố "s__" (s__attendee_signup_required, ...) | Đúng như kết quả mong đợi | **Pass** |
