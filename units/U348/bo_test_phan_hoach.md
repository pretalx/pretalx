# U348 · `Filterable.filterset` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 84–94)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U348_Filterable_filterset.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| get_view_filters(context) | P1: danh sách filter không rỗng; P2: rỗng/None -> None | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U348-BB-01 | get_view_filters(context): P1 | get_view_filters trả [StateFilter]; filter_table_name='submission' | GET ?state=accepted; truy cập view.filterset | Trả TableFilterSet với data=request.GET, form_id='filter-form-submission', context.event=request.event | Đúng như kết quả mong đợi | Pass |
| U348-BB-02 | get_view_filters(context): P2 | get_view_filters trả [] | truy cập view.filterset | Trả None | Đúng như kết quả mong đợi | Pass |
