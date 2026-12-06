# Kiểm thử Hộp đen hợp nhất — V2-182 (`ReviewSubmission.post`)

- **File nguồn:** `src/pretalx/orga/views/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_182_ReviewSubmission_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số bài bỏ qua trong phiên (session['<slug>_ignored_reviews']) | Số lượng phần tử (bước nhảy 1) | 2 bài | 0 (không thể < 0), 1 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Hành động gửi biểu mẫu (POST['review_submit']), Đánh giá hiện có của người dùng (Review), Số bài chưa đánh giá còn lại.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Hành động gửi biểu mẫu (POST['review_submit']) | A1: 'abstain'; A2: 'skip_for_now'; A3: 'save', rỗng hoặc thiếu (mặc định lưu); A4: 'save_and_next' hoặc giá trị khác | — |
| Đánh giá hiện có của người dùng (Review) | R1: Chưa có đánh giá; R2: Đã có đánh giá | — |
| Số bài bỏ qua trong phiên (session['<slug>_ignored_reviews']) | I1: Chưa có hoặc rỗng (0 bài); I2: Có từ 1 bài trở lên | I3: Đã chứa sẵn mã bài hiện tại (gây trùng lặp khi bỏ qua lại) |
| Số bài chưa đánh giá còn lại | N1: Từ 1 bài trở lên ngoài bài hiện tại; N0: 0 bài còn lại | — |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-182-BB-01` | Phân hoạch | review_submit: A1; review hiện có: R1; ignored_reviews: I1; số còn lại: N1 | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review; session không có conf_ignored_reviews | POST review_submit=abstain trên ABC | Tạo Review(user=U, submission=ABC) không score; 302 redirect tới get_success_url (trang review DEF) | Đúng như kết quả mong đợi | **Pass** |
| `V2-182-BB-02` | Phân hoạch | review_submit: A1; review hiện có: R2; ignored_reviews: I2; số còn lại: N0 | event slug 'conf'; reviewer U; chỉ có submission ABC (pk=10); U đã có review ABC; session['conf_ignored_reviews']=[10] | POST review_submit=abstain trên ABC | Không tạo review mới (get_or_create, số review U-ABC vẫn 1); không còn submission chưa review → ignore list reset về []; message success 'You have no proposals left to review!'; 302 tới event.orga_urls.reviews | Đúng như kết quả mong đợi | **Pass** |
| `V2-182-BB-03` | Phân hoạch | review_submit: A3 ('save'); review hiện có: R2 | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review; U đã có review ABC score 1 | POST review_submit=save, score=3 trên ABC | Review cũ được cập nhật score 3 (không tạo review mới); 302 tới ABC.orga_urls.reviews | Đúng như kết quả mong đợi | **Pass** |
| `V2-182-BB-04` | Phân hoạch | review_submit: A3 (thiếu); review hiện có: R1; số còn lại: N1 | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review | POST score hợp lệ, không có review_submit | Đi vào super().post (CreateOrUpdateView): Review được validate và lưu; vì review_submit=None ≠ 'save' nên get_success_url chọn submission chưa review kế tiếp → 302 tới DEF.orga_urls.reviews | Đúng như kết quả mong đợi | **Pass** |
| `V2-182-BB-05` | Phân hoạch | review_submit: A4; review hiện có: R1; số còn lại: N1 | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review | POST review_submit=save_and_next, score hợp lệ trên ABC | Đi vào super().post: Review(user=U, submission=ABC) được lưu; get_success_url chọn submission chưa review kế tiếp → 302 tới DEF.orga_urls.reviews | Đúng như kết quả mong đợi | **Pass** |
| `V2-182-BB-06` | Phân hoạch | review_submit: A2; ignored_reviews: I3 (pk trùng) | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review; session['conf_ignored_reviews']=[10] | POST skip_for_now lại trên ABC | Mong đợi list không trùng ([10]); thực tế thành [10, 10] [NGHI LỖI: không loại trùng pk trong ignore list] | Fail (NGHI LỖI: không loại trùng pk trong ignore list) | **Fail** |
| `V2-182-BB-07` | Biên | review_submit: A2; ignored_reviews: I1 / 0 phần tử (min) | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review | POST review_submit=skip_for_now trên ABC, session trống | session['conf_ignored_reviews']=[10]; 302 tới DEF.orga_urls.reviews | Đúng như kết quả mong đợi | **Pass** |
| `V2-182-BB-08` | Cận biên | review_submit: A2; ignored_reviews: I2 / 1 phần tử (min+1) | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review; session['conf_ignored_reviews']=[11]; thêm GHI (pk=12) chưa review | POST skip_for_now trên ABC | Danh sách gồm [11, 10]; 302 tới GHI.orga_urls.reviews | Đúng như kết quả mong đợi | **Pass** |
