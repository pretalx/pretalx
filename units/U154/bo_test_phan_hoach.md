# U154 · `ActionsColumn._render_button` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 330–354)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U154_ActionsColumn__render_button.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| label | P1: có (truthy); P2: None/'' | - | không có biên số – chỉ phân hoạch |
| action['title'] | P1: có; P2: không | - | không có biên số – chỉ phân hoạch |
| action['icon'] | P1: có; P2: không | - | không có biên số – chỉ phân hoạch |
| url | P1: None; P2: chuỗi url | - | không có biên số – chỉ phân hoạch |
| extra_class/extra_attrs/dialog | P1: không có; P2: có extra_class; P3: dialog=True | - | không có biên số – chỉ phân hoạch |
| action['color'] khi có label | P1: có | P2: thiếu | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U154-BB-01 | label: P1; action['title']: P1; action['icon']: P1; url: P2; extra_class/extra_attrs/dialog: P1; action['color'] khi có label: P1 | action={'color':'info','title':'Edit','icon':'edit'} | url='/e/1', label='Sửa' | '<a href="/e/1" class="btn btn-sm btn-info" title="Edit"><i class="fa fa-edit"></i>Sửa</a>' | Đúng như kết quả mong đợi | Pass |
| U154-BB-02 | label: P2; action['title']: P1; action['icon']: P1; url: P1; extra_class/extra_attrs/dialog: P2 | action={'title':'Copy','icon':'copy','extra_class':'copyable-text'} | url=None, label=None | '<button type="button" class="table-action copyable-text" aria-label="Copy" data-toggle="tooltip" data-tooltip="Copy" data-placement="left"><i class="fa fa-copy"></i></button>' | Đúng như kết quả mong đợi | Pass |
| U154-BB-03 | label: P2; action['title']: P2; action['icon']: P2; url: P2; extra_class/extra_attrs/dialog: P3 | action={'dialog':True} | url='/d', label=None | '<a href="/d" class="table-action" data-confirm-dialog></a>' | Đúng như kết quả mong đợi | Pass |
| U154-BB-04 | action['color'] khi có label: P2 | action={'title':'X'} | label='X', url=None | kỳ vọng nút có class mặc định; thực tế KeyError 'color' [NGHI LỖI] | XFAIL (NGHI LỖI: thiếu 'color' gây KeyError khi có label) | XFAIL |
