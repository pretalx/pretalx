# Bộ kiểm thử Hộp đen hợp nhất — V2-319 (`ReviewTable.submissions_reviewed`)

- **File nguồn:** `src/pretalx/orga/tables/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_319_ReviewTable_submissions_reviewed.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.request_user` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `self.request_user.pk`: `0` (biên falsy), `1` (cận biên truthy nhỏ nhất).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.event`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.request_user` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None → trả về Review.objects.none(); P2: user chưa có pk (pk=None hoặc pk=0) → trả về Review.objects.none(); P3: user có pk hợp lệ (pk > 0) → trả về values_list('submission_id', flat=True) | không có phân hoạch không hợp lệ | `self.request_user.pk`: `0` (biên falsy), `1` (cận biên truthy nhỏ nhất) |
| `self.event` | int / miền có thứ tự | Norm (mặc định hợp lệ) | P1: đối tượng Event hợp lệ | không có phân hoạch không hợp lệ | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-319-BB-01` | Phân hoạch | self.request_user: P1; self.event: P1 | self.request_user = None; self.event = event | table.submissions_reviewed | Trả về kết quả của Review.objects.none(), không gọi Review.objects.filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-319-BB-02` | Phân hoạch | self.request_user: P2; self.event: P1 | self.request_user = User(pk=None); self.event = event | table.submissions_reviewed | Trả về kết quả của Review.objects.none(), không gọi Review.objects.filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-319-BB-03` | Phân hoạch | self.request_user: P3; self.event: P1 | self.request_user = User(pk=42); self.event = event | table.submissions_reviewed | Gọi Review.objects.filter(user=request_user, submission__event=event).values_list('submission_id', flat=True) và trả về kết quả | Đúng như kết quả mong đợi | **Pass** |
| `V2-319-BB-04` | Biên | self.request_user.pk = 0 (biên falsy) | self.request_user = User(pk=0); self.event = event | table.submissions_reviewed | Trả về Review.objects.none(), không gọi Review.objects.filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-319-BB-05` | Cận biên | self.request_user.pk = 1 (biên+1, truthy nhỏ nhất) | self.request_user = User(pk=1); self.event = event | table.submissions_reviewed | Gọi Review.objects.filter(user=request_user, submission__event=event).values_list('submission_id', flat=True) và trả về kết quả | Đúng như kết quả mong đợi | **Pass** |
