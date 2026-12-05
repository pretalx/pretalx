# U311 · `event_uses_feedback` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/agenda/rules.py` (dòng 88–90)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U311_event_uses_feedback.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| event (tham số) | P1: Event; P2: đối tượng có thuộc tính .event (submission/talk) | P3: None | không có biên số – chỉ phân hoạch |
| feature flag use_feedback | P1: True | P2: False | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U311-BB-01 | event (tham số): P1; feature flag use_feedback: P1 | event có feature flag use_feedback=True | event_uses_feedback(user, event) | Trả về True | Đúng như kết quả mong đợi | Pass |
| U311-BB-02 | event (tham số): P2; feature flag use_feedback: P2 | submission thuộc event có use_feedback=False | event_uses_feedback(user, submission) | Trả về False (lấy submission.event rồi đọc flag) | Đúng như kết quả mong đợi | Pass |
| U311-BB-03 | event (tham số): P3 | - | event_uses_feedback(user, None) | Trả về giá trị falsy (None) – không ném lỗi [NGHI LỖI: trả None thay vì False, không phải kiểu bool] | XFAIL (NGHI LỖI: trả None thay vì False, không phải kiểu bool) | XFAIL |
