# Kiểm thử Hộp đen hợp nhất — V2-038 (`SubmissionStateChange.form_valid`)

- **File nguồn:** `src/pretalx/orga/views/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_038_SubmissionStateChange_form_valid.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self._target vs self.object.state | P1: trùng nhau (_target == state); P2: khác nhau (_target != state) | — |
| Form.cleaned_data['pending'] | P1: True; P2: False | — |
| Self.object.pending_state (khi _target == state và pending=False) | P1: có pending_state (vẫn gọi self.do); P2: None/rỗng (thoát sớm) | — |
| Kết quả self.do(...) | P1: thành công | P2: ném SubmissionError → messages.error |
| Cặp chuyển trạng thái (current, new_state) & pending_emails.exists() (khi pending=False) | P1: không thuộc ACCEPTED↔REJECTED; P2: thuộc ACCEPTED↔REJECTED, exists() == False; P3: thuộc ACCEPTED↔REJECTED, exists() == True → messages.warning | — |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-038-BB-01` | Phân hoạch | _target==state: P1; pending: P1 | state=ACCEPTED, _target=ACCEPTED | form.cleaned_data={'pending': True} | Gọi messages.info, không gọi self.do, redirect success_url | Đúng như kết quả mong đợi | **Pass** |
| `V2-038-BB-02` | Phân hoạch | _target==state: P1; pending: P2; pending_state: P2 | state=ACCEPTED, _target=ACCEPTED, pending_state=None | form.cleaned_data={'pending': False} | Không gọi self.do, không ghi message, redirect success_url | Đúng như kết quả mong đợi | **Pass** |
| `V2-038-BB-03` | Phân hoạch | _target==state: P1; pending: P2; pending_state: P1 | state=ACCEPTED, _target=ACCEPTED, pending_state=REJECTED | form.cleaned_data={'pending': False} | Gọi self.do(pending=False), redirect success_url | Đúng như kết quả mong đợi | **Pass** |
| `V2-038-BB-04` | Phân hoạch | _target!=state: P2; self.do: P2 | state=SUBMITTED, _target=ACCEPTED, self.do ném SubmissionError('fail') | form.cleaned_data={'pending': False} | Gọi messages.error(..., 'fail'), redirect success_url | Đúng như kết quả mong đợi | **Pass** |
| `V2-038-BB-05` | Phân hoạch | _target!=state: P2; pending: P1; self.do: P1 | state=SUBMITTED, _target=ACCEPTED | form.cleaned_data={'pending': True} | Gọi self.do(pending=True), không kiểm tra mail, redirect success_url | Đúng như kết quả mong đợi | **Pass** |
| `V2-038-BB-06` | Phân hoạch | _target!=state: P2; pending: P2; mail: P3 | state=ACCEPTED -> REJECTED, pending_emails.exists() == True | form.cleaned_data={'pending': False} | Gọi messages.warning, redirect success_url | Đúng như kết quả mong đợi | **Pass** |
| `V2-038-BB-07` | Phân hoạch | _target!=state: P2; pending: P2; mail: P2 | state=REJECTED -> ACCEPTED, pending_emails.exists() == False | form.cleaned_data={'pending': False} | Không gọi messages.warning, redirect success_url | Đúng như kết quả mong đợi | **Pass** |
