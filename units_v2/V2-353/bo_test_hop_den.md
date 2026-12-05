# Bộ kiểm thử Hộp đen hợp nhất — V2-353 (`SubmissionContent.object`)

- **File nguồn:** `src/pretalx/orga/views/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_353_SubmissionContent_object.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `Kết quả tìm kiếm get_object_or_404(self.get_queryset(), code__iexact=code)`, `self.request.path (khi không tìm thấy đối tượng)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `Kết quả tìm kiếm get_object_or_404(self.get_queryset(), code__iexact=code)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: tìm thấy đối tượng → trả về đối tượng; P2: không tìm thấy (Http404) → kiểm tra self.request.path | Không có | không có biên số – chỉ phân hoạch |
| `self.request.path (khi không tìm thấy đối tượng)` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: path.rstrip("/") kết thúc bằng "/new" (có hoặc không có / cuối) → trả về None; P2: không kết thúc bằng "/new" → trả về đối tượng Http404 | Không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-353-BB-01` | Phân hoạch | tìm kiếm: P1 (tìm thấy) | get_object_or_404 trả về submission | kwargs={"code": "ABC123"}, path="/orga/event/e/submissions/ABC123/" | Trả về đúng đối tượng submission | Đúng như kết quả mong đợi | **Pass** |
| `V2-353-BB-02` | Phân hoạch | tìm kiếm: P2 (Http404); path: P1 (.../new/) | get_object_or_404 ném Http404("not found") | kwargs={}, path="/orga/event/e/submissions/new/" | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-353-BB-03` | Phân hoạch | tìm kiếm: P2 (Http404); path: P1 (.../new không dấu / cuối) | get_object_or_404 ném Http404("not found") | kwargs={}, path="/orga/event/e/submissions/new" | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-353-BB-04` | Phân hoạch | tìm kiếm: P2 (Http404); path: P2 (không kết thúc bằng "/new") | get_object_or_404 ném err = Http404("not found") | kwargs={"code": "NOPE"}, path="/orga/event/e/submissions/NOPE/" | Trả về chính đối tượng err (isinstance(result, Http404)) | Đúng như kết quả mong đợi | **Pass** |
