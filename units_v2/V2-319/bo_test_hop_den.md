# Kiểm thử Hộp đen hợp nhất — V2-319 (`ReviewTable.submissions_reviewed`)

- **File nguồn:** `src/pretalx/orga/tables/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_319_ReviewTable_submissions_reviewed.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Self.request_user | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | `self.request_user.pk`: `0` (biên falsy), `1` (cận biên truthy nhỏ nhất) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Self.event.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.request_user | P1: None → trả về Review.objects.none(); P2: user chưa có pk (pk=None hoặc pk=0) → trả về Review.objects.none(); P3: user có pk hợp lệ (pk > 0) → trả về values_list('submission_id', flat=True) | không có phân hoạch không hợp lệ |
| Self.event | P1: đối tượng Event hợp lệ | không có phân hoạch không hợp lệ |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-319-BB-01` | Phân hoạch | self.request_user: P1; self.event: P1 | self.request_user = None; self.event = event | table.submissions_reviewed | Trả về kết quả của Review.objects.none(), không gọi Review.objects.filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-319-BB-02` | Phân hoạch | self.request_user: P2; self.event: P1 | self.request_user = User(pk=None); self.event = event | table.submissions_reviewed | Trả về kết quả của Review.objects.none(), không gọi Review.objects.filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-319-BB-03` | Phân hoạch | self.request_user: P3; self.event: P1 | self.request_user = User(pk=42); self.event = event | table.submissions_reviewed | Gọi Review.objects.filter(user=request_user, submission__event=event).values_list('submission_id', flat=True) và trả về kết quả | Đúng như kết quả mong đợi | **Pass** |
| `V2-319-BB-04` | Biên | self.request_user.pk = 0 (biên falsy) | self.request_user = User(pk=0); self.event = event | table.submissions_reviewed | Trả về Review.objects.none(), không gọi Review.objects.filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-319-BB-05` | Cận biên | self.request_user.pk = 1 (biên+1, truthy nhỏ nhất) | self.request_user = User(pk=1); self.event = event | table.submissions_reviewed | Gọi Review.objects.filter(user=request_user, submission__event=event).values_list('submission_id', flat=True) và trả về kết quả | Đúng như kết quả mong đợi | **Pass** |
