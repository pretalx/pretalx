# Bộ kiểm thử Hộp đen hợp nhất — V2-038 (`SubmissionStateChange.form_valid`)

- **File nguồn:** `src/pretalx/orga/views/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_038_SubmissionStateChange_form_valid.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self._target vs self.object.state`, `form.cleaned_data['pending']`, `self.object.pending_state (khi _target == state và pending=False)`, `Kết quả self.do(...)`, `Cặp chuyển trạng thái (current, new_state) & pending_emails.exists() (khi pending=False)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self._target vs self.object.state` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: trùng nhau (_target == state); P2: khác nhau (_target != state) | — | không có biên số (Enum) |
| `form.cleaned_data['pending']` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: True; P2: False | — | không có biên số (bool) |
| `self.object.pending_state (khi _target == state và pending=False)` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: có pending_state (vẫn gọi self.do); P2: None/rỗng (thoát sớm) | — | không có biên số |
| `Kết quả self.do(...)` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: thành công | P2: ném SubmissionError → messages.error | không có biên số |
| `Cặp chuyển trạng thái (current, new_state) & pending_emails.exists() (khi pending=False)` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: không thuộc ACCEPTED↔REJECTED; P2: thuộc ACCEPTED↔REJECTED, exists() == False; P3: thuộc ACCEPTED↔REJECTED, exists() == True → messages.warning | — | không có biên số |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-038-BB-01` | Phân hoạch | _target==state: P1; pending: P1 | state=ACCEPTED, _target=ACCEPTED | form.cleaned_data={'pending': True} | Gọi messages.info, không gọi self.do, redirect success_url | Đúng như kết quả mong đợi | **Pass** |
| `V2-038-BB-02` | Phân hoạch | _target==state: P1; pending: P2; pending_state: P2 | state=ACCEPTED, _target=ACCEPTED, pending_state=None | form.cleaned_data={'pending': False} | Không gọi self.do, không ghi message, redirect success_url | Đúng như kết quả mong đợi | **Pass** |
| `V2-038-BB-03` | Phân hoạch | _target==state: P1; pending: P2; pending_state: P1 | state=ACCEPTED, _target=ACCEPTED, pending_state=REJECTED | form.cleaned_data={'pending': False} | Gọi self.do(pending=False), redirect success_url | Đúng như kết quả mong đợi | **Pass** |
| `V2-038-BB-04` | Phân hoạch | _target!=state: P2; self.do: P2 | state=SUBMITTED, _target=ACCEPTED, self.do ném SubmissionError('fail') | form.cleaned_data={'pending': False} | Gọi messages.error(..., 'fail'), redirect success_url | Đúng như kết quả mong đợi | **Pass** |
| `V2-038-BB-05` | Phân hoạch | _target!=state: P2; pending: P1; self.do: P1 | state=SUBMITTED, _target=ACCEPTED | form.cleaned_data={'pending': True} | Gọi self.do(pending=True), không kiểm tra mail, redirect success_url | Đúng như kết quả mong đợi | **Pass** |
| `V2-038-BB-06` | Phân hoạch | _target!=state: P2; pending: P2; mail: P3 | state=ACCEPTED -> REJECTED, pending_emails.exists() == True | form.cleaned_data={'pending': False} | Gọi messages.warning, redirect success_url | Đúng như kết quả mong đợi | **Pass** |
| `V2-038-BB-07` | Phân hoạch | _target!=state: P2; pending: P2; mail: P2 | state=REJECTED -> ACCEPTED, pending_emails.exists() == False | form.cleaned_data={'pending': False} | Không gọi messages.warning, redirect success_url | Đúng như kết quả mong đợi | **Pass** |
