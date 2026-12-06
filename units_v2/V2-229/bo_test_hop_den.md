# Kiểm thử Hộp đen hợp nhất — V2-229 (`SubmissionsListView.drafts`)

- **File nguồn:** `src/pretalx/cfp/views/user.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_229_SubmissionsListView_drafts.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số bản nháp trả về từ truy vấn | Số lượng phần tử (bước nhảy 1) | 3 bản nháp | 0, 1 (không thể < 0); lặp 2 bản nháp |

*Các biến còn lại chỉ là đối tượng ngữ cảnh (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Sự kiện hiện tại (self.request.event), Người dùng hiện tại (self.request.user).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Sự kiện hiện tại (self.request.event) | P1: đối tượng sự kiện hợp lệ → dùng để lọc bản nháp và gán vào từng bản nháp | không có |
| Người dùng hiện tại (self.request.user) | P1: đối tượng người dùng hợp lệ → dùng để lọc bản nháp theo tác giả | không có |
| Danh sách bản nháp trả về từ truy vấn | P1: rỗng (0 phần tử) → trả về []; P2: có ≥ 1 bản nháp → gán event và trả về danh sách | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-229-BB-01` | Phân hoạch | event: P1; user: P1; drafts: P1 | stub Submission.all_objects.filter(...).with_cfp_page_data() trả về [] | view.drafts | Lọc với event=request.event, speakers__user=request.user, state=SubmissionStates.DRAFT; trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-229-BB-02` | Phân hoạch | event: P1; user: P1; drafts: P2 | stub trả về [d1, d2] (có event=None) | view.drafts | Trả về [d1, d2] với d1.event is request.event và d2.event is request.event | Đúng như kết quả mong đợi | **Pass** |
| `V2-229-BB-03` | Biên | len(drafts) == 0 (vòng lặp 0 lần) | stub truy vấn trả về [] | view.drafts | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-229-BB-04` | Cận biên | len(drafts) == 1 (vòng lặp 1 lần) | stub truy vấn trả về [d1] | view.drafts | Trả về [d1] với d1.event is request.event | Đúng như kết quả mong đợi | **Pass** |
| `V2-229-BB-05` | Cận biên | len(drafts) == 2 (vòng lặp 2 lần) | stub truy vấn trả về [d1, d2] | view.drafts | Trả về [d1, d2] với d1.event is request.event và d2.event is request.event | Đúng như kết quả mong đợi | **Pass** |
