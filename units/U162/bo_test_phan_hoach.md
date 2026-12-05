# U162 · `OrgaTableMixin.get_table_pagination` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/generic.py` (dòng 712–728)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U162_OrgaTableMixin_get_table_pagination.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| table.is_dragsort | P1: False/không có; P2: True -> False | - | không có biên số – chỉ phân hoạch |
| GET paginate & is_table_print | P1: paginate='0' & print -> False; P2: paginate='0' & không print; P3: không có paginate | - | không có biên số – chỉ phân hoạch |
| kết quả super().get_table_pagination | P1: dict (có phân trang); P2: False | - | không có biên số – chỉ phân hoạch |
| request.user | P1: đã đăng nhập; P2: ẩn danh | - | không có biên số – chỉ phân hoạch |
| GET page_size | P1: số >=1 (kẹp 250) | P2: thiếu/không hợp lệ/<1 | 0, 1, 250, 251 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U162-BB-01 | table.is_dragsort: P2 | table.is_dragsort=True; user đăng nhập | GET ?page_size=30 | Trả False; không lưu preferences | Đúng như kết quả mong đợi | Pass |
| U162-BB-02 | table.is_dragsort: P1; GET paginate & is_table_print: P1 | is_table_print=True | GET ?paginate=0 | Trả False | Đúng như kết quả mong đợi | Pass |
| U162-BB-03 | table.is_dragsort: P1; GET paginate & is_table_print: P2; kết quả super().get_table_pagination: P1; request.user: P1; GET page_size: P1 | is_table_print=False; user orga đăng nhập; table.name='submission'; event=democon | GET ?paginate=0&page_size=30 | Trả dict super (per_page); preferences 'tables.submission.page_size'=30 được lưu (commit=True) | Đúng như kết quả mong đợi | Pass |
| U162-BB-04 | table.is_dragsort: P1; GET paginate & is_table_print: P3; kết quả super().get_table_pagination: P1; request.user: P2; GET page_size: P1 | user ẩn danh | GET ?page_size=30 | Không gọi get_event_preferences; trả dict super | Đúng như kết quả mong đợi | Pass |
| U162-BB-05 | table.is_dragsort: P1; GET paginate & is_table_print: P3; kết quả super().get_table_pagination: P2; request.user: P1; GET page_size: P1 | table_pagination=False trên view; user đăng nhập | GET ?page_size=30 | Trả False; không lưu preferences | Đúng như kết quả mong đợi | Pass |
| U162-BB-06 | table.is_dragsort: P1; GET paginate & is_table_print: P3; kết quả super().get_table_pagination: P1; request.user: P1; GET page_size: P2 | user đăng nhập | GET ?page_size=abc | Trả dict super; không lưu preferences | Đúng như kết quả mong đợi | Pass |
