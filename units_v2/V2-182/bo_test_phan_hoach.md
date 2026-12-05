# U216 · `ReviewSubmission.post` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/review.py` (dòng 693–706)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U216_ReviewSubmission_post.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `session['<slug>_ignored_reviews']`, `POST['review_submit']`, `review hiện có của user cho submission`, `số submission chưa review còn lại`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`session['<slug>_ignored_reviews']`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| POST['review_submit'] | A1: 'abstain'; A2: 'skip_for_now'; A3: 'save'/thiếu/'' (→ 'save'); A4: 'save_and_next'/khác (→ xử lý form) | - | không có biên số – chỉ phân hoạch |
| review hiện có của user cho submission | R1: chưa có; R2: đã có | - | không có biên số – chỉ phân hoạch |
| session['<slug>_ignored_reviews'] | I1: thiếu/None; I2: list có phần tử | - | số phần tử: 0, 1 |
| số submission chưa review còn lại | N1: ≥1 (ngoài submission hiện tại); N0: 0 | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U216-BB-01 | review_submit: A1; review hiện có: R1; ignored_reviews: I1; số còn lại: N1 | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review; session không có conf_ignored_reviews | POST review_submit=abstain trên ABC | Tạo Review(user=U, submission=ABC) không score; 302 redirect tới get_success_url (trang review DEF) | Đúng như kết quả mong đợi | Pass |
| U216-BB-02 | review_submit: A1; review hiện có: R2; ignored_reviews: I2; số còn lại: N0 | event slug 'conf'; reviewer U; chỉ có submission ABC (pk=10); U đã có review ABC; session['conf_ignored_reviews']=[10] | POST review_submit=abstain trên ABC | Không tạo review mới (get_or_create, số review U-ABC vẫn 1); không còn submission chưa review → ignore list reset về []; message success 'You have no proposals left to review!'; 302 tới event.orga_urls.reviews | Đúng như kết quả mong đợi | Pass |
| U216-BB-03 | review_submit: A3 ('save'); review hiện có: R2 | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review; U đã có review ABC score 1 | POST review_submit=save, score=3 trên ABC | Review cũ được cập nhật score 3 (không tạo review mới); 302 tới ABC.orga_urls.reviews | Đúng như kết quả mong đợi | Pass |
| U216-BB-04 | review_submit: A3 (thiếu); review hiện có: R1; số còn lại: N1 | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review | POST score hợp lệ, không có review_submit | Đi vào super().post (CreateOrUpdateView): Review được validate và lưu; vì review_submit=None ≠ 'save' nên get_success_url chọn submission chưa review kế tiếp → 302 tới DEF.orga_urls.reviews | Đúng như kết quả mong đợi | Pass |
| U216-BB-05 | review_submit: A4; review hiện có: R1; số còn lại: N1 | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review | POST review_submit=save_and_next, score hợp lệ trên ABC | Đi vào super().post: Review(user=U, submission=ABC) được lưu; get_success_url chọn submission chưa review kế tiếp → 302 tới DEF.orga_urls.reviews | Đúng như kết quả mong đợi | Pass |
| U216-BB-06 | review_submit: A2; ignored_reviews: I2 (pk trùng) | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review; session['conf_ignored_reviews']=[10] | POST skip_for_now lại trên ABC | Mong đợi list không trùng ([10]); thực tế thành [10, 10] [NGHI LỖI: không loại trùng pk trong ignore list] | XFAIL (NGHI LỖI: không loại trùng pk trong ignore list) | XFAIL |
