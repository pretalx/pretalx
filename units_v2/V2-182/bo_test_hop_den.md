# Bộ kiểm thử Hộp đen hợp nhất — V2-182 (`ReviewSubmission.post`)

- **File nguồn:** `src/pretalx/orga/views/review.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_182_ReviewSubmission_post.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `session['<slug>_ignored_reviews']` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử: 0, 1.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `POST['review_submit']`, `review hiện có của user cho submission`, `số submission chưa review còn lại`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `POST['review_submit']` | int / số lượng phần tử | Norm (mặc định hợp lệ) | A1: 'abstain'; A2: 'skip_for_now'; A3: 'save'/thiếu/'' (→ 'save'); A4: 'save_and_next'/khác (→ xử lý form) | - | Không có biên số – chỉ phân hoạch |
| `review hiện có của user cho submission` | int / số lượng phần tử | Norm (mặc định hợp lệ) | R1: chưa có; R2: đã có | - | Không có biên số – chỉ phân hoạch |
| `session['<slug>_ignored_reviews']` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | I1: thiếu/None; I2: list có phần tử | - | số phần tử: 0, 1 |
| `số submission chưa review còn lại` | int / số lượng phần tử | Norm (mặc định hợp lệ) | N1: ≥1 (ngoài submission hiện tại); N0: 0 | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U216-BB-01` | Phân hoạch | review_submit: A1; review hiện có: R1; ignored_reviews: I1; số còn lại: N1 | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review; session không có conf_ignored_reviews | POST review_submit=abstain trên ABC | Tạo Review(user=U, submission=ABC) không score; 302 redirect tới get_success_url (trang review DEF) | Đúng như kết quả mong đợi | **Pass** |
| `U216-BB-02` | Phân hoạch | review_submit: A1; review hiện có: R2; ignored_reviews: I2; số còn lại: N0 | event slug 'conf'; reviewer U; chỉ có submission ABC (pk=10); U đã có review ABC; session['conf_ignored_reviews']=[10] | POST review_submit=abstain trên ABC | Không tạo review mới (get_or_create, số review U-ABC vẫn 1); không còn submission chưa review → ignore list reset về []; message success 'You have no proposals left to review!'; 302 tới event.orga_urls.reviews | Đúng như kết quả mong đợi | **Pass** |
| `U216-BB-03` | Phân hoạch | review_submit: A3 ('save'); review hiện có: R2 | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review; U đã có review ABC score 1 | POST review_submit=save, score=3 trên ABC | Review cũ được cập nhật score 3 (không tạo review mới); 302 tới ABC.orga_urls.reviews | Đúng như kết quả mong đợi | **Pass** |
| `U216-BB-04` | Phân hoạch | review_submit: A3 (thiếu); review hiện có: R1; số còn lại: N1 | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review | POST score hợp lệ, không có review_submit | Đi vào super().post (CreateOrUpdateView): Review được validate và lưu; vì review_submit=None ≠ 'save' nên get_success_url chọn submission chưa review kế tiếp → 302 tới DEF.orga_urls.reviews | Đúng như kết quả mong đợi | **Pass** |
| `U216-BB-05` | Phân hoạch | review_submit: A4; review hiện có: R1; số còn lại: N1 | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review | POST review_submit=save_and_next, score hợp lệ trên ABC | Đi vào super().post: Review(user=U, submission=ABC) được lưu; get_success_url chọn submission chưa review kế tiếp → 302 tới DEF.orga_urls.reviews | Đúng như kết quả mong đợi | **Pass** |
| `U216-BB-06` | Phân hoạch | review_submit: A2; ignored_reviews: I2 (pk trùng) | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review; session['conf_ignored_reviews']=[10] | POST skip_for_now lại trên ABC | Mong đợi list không trùng ([10]); thực tế thành [10, 10] [NGHI LỖI: không loại trùng pk trong ignore list] | XFAIL (NGHI LỖI: không loại trùng pk trong ignore list) | **XFAIL** |
| `U216-BB-07` | Biên | review_submit: A2; ignored_reviews: I1 / 0 phần tử (min) | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review | POST review_submit=skip_for_now trên ABC, session trống | session['conf_ignored_reviews']=[10]; 302 tới DEF.orga_urls.reviews | Đúng như kết quả mong đợi | **Pass** |
| `U216-BB-08` | Cận biên | review_submit: A2; ignored_reviews: I2 / 1 phần tử (min+1) | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review; session['conf_ignored_reviews']=[11]; thêm GHI (pk=12) chưa review | POST skip_for_now trên ABC | Danh sách gồm [11, 10]; 302 tới GHI.orga_urls.reviews | Đúng như kết quả mong đợi | **Pass** |
