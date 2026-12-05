# U125 · `ReviewScoreCategoryForm.save` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/interfaces/forms/review.py` (dòng 221–239)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U125_ReviewScoreCategoryForm_save.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| score cũ có field thay đổi (changed_data chứa _<id>) | P1: có thay đổi; P2: không đổi | - | không có biên số – chỉ phân hoạch |
| Input [self] → value của score cũ | P1: số (kể cả 0); P2: None hoặc '' (xóa) | - | value: None, 0, 1 |
| score mới (new_label_ids) | P1: value không None và label; P2: thiếu label; P3: value None | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U125-BB-01 | score cũ thay đổi: P1; value score cũ: P1; score mới: P1 | category có S1(value=1,label='ok'); new_label_ids=['n1'] | value_1=3, label_1='great', value_n1=5, label_n1='top' | S1 cập nhật value=3, label='great'; tạo ReviewScore(category=instance, value=5, label='top'); trả về instance đã lưu | Đúng như kết quả mong đợi | Pass |
| U125-BB-02 | score cũ thay đổi: P1; value score cũ: P2; score mới: P2 | S1 tồn tại; new_label_ids=['n1'] | value_1=None, value_n1=5, label_n1='' | S1 bị xóa khỏi DB; không tạo score mới (thiếu label) | Đúng như kết quả mong đợi | Pass |
| U125-BB-03 | score cũ thay đổi: P2; score mới: P3 | S1 value=1 không đổi gì; new_label_ids=['n1']; bỏ ràng buộc required của value_n1 (nếu không thì value_n1=None không qua validation) | giữ nguyên value_1/label_1; value_n1=None, label_n1='x' | S1 không bị save lại; không tạo score mới | Đúng như kết quả mong đợi | Pass |
