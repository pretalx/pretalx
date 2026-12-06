# Kiểm thử Hộp đen hợp nhất — V2-038 (`SubmissionStateChange.form_valid`)

- **File nguồn:** `src/pretalx/orga/views/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_038_SubmissionStateChange_form_valid.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Không có biến mang biên số | — | — | Chỉ áp dụng phân hoạch ở Mục 2 |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Trạng thái đích (self._target) | P1: Trùng trạng thái hiện tại của bài nộp; P2: Khác trạng thái hiện tại (chuyển qua lại giữa ACCEPTED và REJECTED); P3: Khác trạng thái hiện tại (cặp chuyển trạng thái khác) | — |
| Cờ lưu trạng thái chờ (pending) | P1: Bật (True); P2: Tắt (False) | — |
| Trạng thái chờ hiện có (pending_state) | P1: Có giá trị (khi trùng trạng thái và pending=False vẫn gọi self.do); P2: Rỗng hoặc None (thoát sớm) | — |
| Kết quả thực thi chuyển trạng thái (self.do) | P1: Thành công | P2: Ném lỗi SubmissionError → ghi messages.error |
| Email nháp liên quan (pending_emails) | P1: Có ít nhất 1 email nháp → ghi messages.warning khi chuyển ACCEPTED↔REJECTED; P2: Không có email nháp → không cảnh báo | — |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-038-BB-01` | Phân hoạch | self._target: P1; pending: P1 | state=ACCEPTED, _target=ACCEPTED | form.cleaned_data={'pending': True} | Gọi messages.info, không gọi self.do, redirect success_url | Đúng như kết quả mong đợi | **Pass** |
| `V2-038-BB-02` | Phân hoạch | self._target: P1; pending: P2; pending_state: P2 | state=ACCEPTED, _target=ACCEPTED, pending_state=None | form.cleaned_data={'pending': False} | Không gọi self.do, không ghi message, redirect success_url | Đúng như kết quả mong đợi | **Pass** |
| `V2-038-BB-03` | Phân hoạch | self._target: P1; pending: P2; pending_state: P1 | state=ACCEPTED, _target=ACCEPTED, pending_state=REJECTED | form.cleaned_data={'pending': False} | Gọi self.do(pending=False), redirect success_url | Đúng như kết quả mong đợi | **Pass** |
| `V2-038-BB-04` | Phân hoạch | self._target: P3; self.do: P2 | state=SUBMITTED, _target=ACCEPTED, self.do ném SubmissionError('fail') | form.cleaned_data={'pending': False} | Gọi messages.error(..., 'fail'), redirect success_url | Đúng như kết quả mong đợi | **Pass** |
| `V2-038-BB-05` | Phân hoạch | self._target: P3; pending: P1; self.do: P1 | state=SUBMITTED, _target=ACCEPTED | form.cleaned_data={'pending': True} | Gọi self.do(pending=True), không kiểm tra mail, redirect success_url | Đúng như kết quả mong đợi | **Pass** |
| `V2-038-BB-06` | Phân hoạch | self._target: P2; pending: P2; pending_emails: P1 | state=ACCEPTED -> REJECTED, pending_emails.exists() == True | form.cleaned_data={'pending': False} | Gọi messages.warning, redirect success_url | Đúng như kết quả mong đợi | **Pass** |
| `V2-038-BB-07` | Phân hoạch | self._target: P2; pending: P2; pending_emails: P2 | state=REJECTED -> ACCEPTED, pending_emails.exists() == False | form.cleaned_data={'pending': False} | Không gọi messages.warning, redirect success_url | Đúng như kết quả mong đợi | **Pass** |
