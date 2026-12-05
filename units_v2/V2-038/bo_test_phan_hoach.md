# V2-038 · `SubmissionStateChange.form_valid` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 254–305)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_038_SubmissionStateChange_form_valid.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self._target` vs `self.object.state` | P1: trùng nhau (`_target == state`); P2: khác nhau (`_target != state`) | — | không có biên số (Enum) |
| `form.cleaned_data["pending"]` | P1: `True`; P2: `False` | — | không có biên số (bool) |
| `self.object.pending_state` (khi `_target == state` và `pending=False`) | P1: có `pending_state` (vẫn gọi `self.do`); P2: `None`/rỗng (thoát sớm) | — | không có biên số |
| Kết quả `self.do(...)` | P1: thành công | P2: ném `SubmissionError` → `messages.error` | không có biên số |
| Cặp chuyển trạng thái `(current, new_state)` & `pending_emails.exists()` (khi `pending=False`) | P1: không thuộc `ACCEPTED↔REJECTED`; P2: thuộc `ACCEPTED↔REJECTED`, `exists() == False`; P3: thuộc `ACCEPTED↔REJECTED`, `exists() == True` → `messages.warning` | — | không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-038-BB-01 | `_target==state`: P1; `pending`: P1 | `state=ACCEPTED, _target=ACCEPTED` | `form.cleaned_data={"pending": True}` | Gọi `messages.info`, không gọi `self.do`, redirect `success_url` | Đúng như kết quả mong đợi | Pass |
| V2-038-BB-02 | `_target==state`: P1; `pending`: P2; `pending_state`: P2 | `state=ACCEPTED, _target=ACCEPTED, pending_state=None` | `form.cleaned_data={"pending": False}` | Không gọi `self.do`, không ghi message, redirect `success_url` | Đúng như kết quả mong đợi | Pass |
| V2-038-BB-03 | `_target==state`: P1; `pending`: P2; `pending_state`: P1 | `state=ACCEPTED, _target=ACCEPTED, pending_state=REJECTED` | `form.cleaned_data={"pending": False}` | Gọi `self.do(pending=False)`, redirect `success_url` | Đúng như kết quả mong đợi | Pass |
| V2-038-BB-04 | `_target!=state`: P2; `self.do`: P2 | `state=SUBMITTED, _target=ACCEPTED`, `self.do` ném `SubmissionError("fail")` | `form.cleaned_data={"pending": False}` | Gọi `messages.error(..., "fail")`, redirect `success_url` | Đúng như kết quả mong đợi | Pass |
| V2-038-BB-05 | `_target!=state`: P2; `pending`: P1; `self.do`: P1 | `state=SUBMITTED, _target=ACCEPTED` | `form.cleaned_data={"pending": True}` | Gọi `self.do(pending=True)`, không kiểm tra mail, redirect `success_url` | Đúng như kết quả mong đợi | Pass |
| V2-038-BB-06 | `_target!=state`: P2; `pending`: P2; mail: P3 | `state=ACCEPTED -> REJECTED`, `pending_emails.exists() == True` | `form.cleaned_data={"pending": False}` | Gọi `messages.warning`, redirect `success_url` | Đúng như kết quả mong đợi | Pass |
| V2-038-BB-07 | `_target!=state`: P2; `pending`: P2; mail: P2 | `state=REJECTED -> ACCEPTED`, `pending_emails.exists() == False` | `form.cleaned_data={"pending": False}` | Không gọi `messages.warning`, redirect `success_url` | Đúng như kết quả mong đợi | Pass |
