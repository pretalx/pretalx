# Kiểm thử Hộp đen hợp nhất — V2-006 (`WriteSessionMailForm.clean`)

- **File nguồn:** `src/pretalx/mail/interfaces/forms/compose.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_006_WriteSessionMailForm_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số bài nộp chọn thêm (submissions) | Số lượng phần tử (bước nhảy 1) | 2 bài nộp | 0 bài (biên rỗng, không thể < 0), 1 bài (cận trên) |
| Số diễn giả chọn thêm (speakers) | Số lượng phần tử (bước nhảy 1) | 2 diễn giả | 0 diễn giả (biên rỗng, không thể < 0), 1 diễn giả (cận trên) |
| Số khung giờ hiển thị trên lịch hiện tại | Số lượng phần tử (bước nhảy 1) | 3 khung giờ | 0 khung giờ (biên rỗng, không thể < 0), 1 khung giờ (cận trên), 2 khung giờ (nhiều khung giờ) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Cờ lọc bài nộp, Trạng thái tổng hợp nguồn người nhận, Bộ lọc diễn giả quản lý, Email hiệu lực của diễn giả.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Cờ lọc bài nộp (has_filters) | P1: Bật (True); P2: Tắt (False) | — |
| Số bài nộp chọn thêm (submissions) | P1: Rỗng (0 bài); P2: Từ 1 mã bài trở lên | — |
| Số diễn giả chọn thêm (speakers) | P1: Rỗng (0 diễn giả); P2: Từ 1 diễn giả trở lên | — |
| Trạng thái tổng hợp nguồn người nhận | P1: Có ít nhất một nguồn người nhận (bộ lọc hoặc bài nộp hoặc diễn giả) | I1: Cả ba nguồn đều rỗng (báo lỗi ValidationError) |
| Số khung giờ hiển thị trên lịch hiện tại | P1: Chưa có lịch; P2: Có lịch với ít nhất 1 khung giờ hiển thị; P3: Có lịch nhưng 0 khung giờ hiển thị | — |
| Bộ lọc diễn giả quản lý (managed_recipients) | P1: Không lọc (None); P2: 'exclude' (giữ diễn giả có tài khoản); P3: 'only' (giữ diễn giả không có tài khoản) | — |
| Email hiệu lực của diễn giả | P1: Có email; P2: Trống (đưa vào danh sách không liên hệ được) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-006-BB-01` | Phân hoạch | has_filters: P1; submissions: P1; speakers: P1; Nguồn người nhận: P1; Khung giờ lịch: P1; managed_recipients: P1; Email diễn giả: P1 | filtered_submissions=[sub A (speakers S1,S2 đều có email)]; event không có current_schedule | has_filters=True, submissions=[], speakers=[], managed_recipients=None | form.is_valid()==True; _recipients==[{'submission':A,'speaker':S1},{'submission':A,'speaker':S2}]; unreachable_recipients==[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-006-BB-02` | Phân hoạch | has_filters: P2; submissions: P2; speakers: P2; Nguồn người nhận: P1; Khung giờ lịch: P2; managed_recipients: P2; Email diễn giả: P2 | sub B code='ABC' có speaker S3 (user_id=5, effective_email=''); current_schedule có slot X (is_visible=True) của B; S4.user_id=None | has_filters=False, submissions=['ABC'], speakers=[S4], managed_recipients='exclude' | _recipients==[{'submission':B,'slot':X,'speaker':S3}] (entry của S4 bị loại); unreachable_recipients==[S3] | Đúng như kết quả mong đợi | **Pass** |
| `V2-006-BB-03` | Phân hoạch | has_filters: P1; submissions: P1; speakers: P2; Nguồn người nhận: P1; Khung giờ lịch: P3; managed_recipients: P3; Email diễn giả: P1 | filtered_submissions=[sub A (speaker S7 user_id=None, có email)]; current_schedule có, A chỉ có slot is_visible=False (0 khung giờ hiển thị); S1.user_id=5, S5.user_id=None, đều có email | has_filters=True, speakers=[S1,S5], managed_recipients='only' | _recipients==[{'submission':A,'speaker':S7},{'speaker':S5}] (entry của A không có khoá 'slot'; S1 bị loại); unreachable_recipients==[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-006-BB-04` | Phân hoạch | has_filters: P2; submissions: P1 (0 bài); speakers: P1 (0 diễn giả); Nguồn người nhận: I1 | has_filters=False | submissions=[], speakers=[] | form.is_valid()==False; non_field_errors chứa 'Please select at least one filter or specific proposals/speakers as recipients.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-006-BB-05` | Biên | Số bài nộp chọn thêm: 1 bài (cận trên biên 0) | sub B code='ABC' speaker S3; has_filters=False | submissions=['ABC'] | _recipients==[{'submission':B,'speaker':S3}] | Đúng như kết quả mong đợi | **Pass** |
| `V2-006-BB-06` | Biên | Số diễn giả chọn thêm: 1 diễn giả (cận trên biên 0) | has_filters=False | speakers=[S4] | _recipients==[{'speaker':S4}] | Đúng như kết quả mong đợi | **Pass** |
| `V2-006-BB-07` | Biên | Số khung giờ hiển thị: 1 khung giờ (cận trên biên 0) | current_schedule có slot X (is_visible=True) của sub A | has_filters=True (A, speaker S1) | _recipients==[{'submission':A,'slot':X,'speaker':S1}] | Đúng như kết quả mong đợi | **Pass** |
| `V2-006-BB-08` | Cận biên | Số khung giờ hiển thị: 2 khung giờ | A có 2 slot visible X,Y; speaker S1 | has_filters=True | 2 entry: (A,X,S1), (A,Y,S1) | Đúng như kết quả mong đợi | **Pass** |
