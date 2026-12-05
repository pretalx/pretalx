# U369 · `CfPTextDetail.form_valid` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 158–179)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U369_CfPTextDetail_form_valid.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.sform.is_valid() | P1: True -> lưu cả cfp và settings | P2: False -> báo lỗi, form_invalid | không có biên số – chỉ phân hoạch |
| dữ liệu thay đổi | P1: có thay đổi -> log 'pretalx.cfp.update'/'pretalx.event.update' với old/new; P2: không thay đổi | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U369-BB-01 | self.sform.is_valid(): P1; dữ liệu thay đổi: P1 | orga; cfp text cũ 'Old'; sform hợp lệ đổi 1 cờ boolean | POST form text='New' kèm cờ settings mới | messages.success phrases.base.saved; cfp lưu text 'New'; sform.save() được gọi; ActivityLog 'pretalx.cfp.update' trên cfp và 'pretalx.event.update' trên event có old/new; trả về redirect của super().form_valid | Đúng như kết quả mong đợi | Pass |
| U369-BB-02 | dữ liệu thay đổi: P2 | orga; sform hợp lệ; dữ liệu gửi lên giống hệt dữ liệu hiện tại | POST form không thay đổi gì | messages.success phrases.base.saved; redirect; không tạo ActivityLog mới (log_action trả None khi không có thay đổi) | Đúng như kết quả mong đợi | Pass |
| U369-BB-03 | self.sform.is_valid(): P2 | mock sform.is_valid()=False | POST hợp lệ cho form chính | messages.error phrases.base.error_saving_changes; trả về form_invalid (HTTP 200); cfp và settings không đổi; không có messages.success | Đúng như kết quả mong đợi | Pass |
