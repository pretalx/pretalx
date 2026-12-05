# U314 · `FeedbackWriteSerializer.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/serializers/feedback.py` (dòng 26–30)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U314_FeedbackWriteSerializer___init.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.event | P1: event có giá trị | P2: None (không có event trong context) | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U314-BB-01 | event: P1 | Event E có 2 talk đã xếp lịch và 2 speaker; talk T2 thuộc event khác | FeedbackWriteSerializer(context={'request': req với event=E}); data={'submission': T2.code, ...} | fields['submission'].queryset == E.talks; fields['speaker'].queryset == E.speakers; is_valid()=False với lỗi ở 'submission' (T2 không thuộc queryset) | Đúng như kết quả mong đợi | Pass |
| U314-BB-02 | event: P2 | Không có request/event trong context | FeedbackWriteSerializer() | Không ném lỗi; queryset của submission/speaker giữ nguyên mặc định | Đúng như kết quả mong đợi | Pass |
