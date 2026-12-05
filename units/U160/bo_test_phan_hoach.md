# U160 · `Button.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/ui.py` (dòng 23–55)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U160_Button___init.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| label/color/size/_type | P1: rỗng → giá trị mặc định của class; P2: khác rỗng → giá trị truyền | - | không có biên số – chỉ phân hoạch |
| icon | P1: '' (mặc định) → icon của class; P2: None → None (tắt icon); P3: chuỗi → chuỗi đó | - | không có biên số – chỉ phân hoạch |
| name/value/extra_classes/_id | P1: gán nguyên | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U160-BB-01 | label/color/size/_type: P1; icon: P1; name/value/extra_classes/_id: P1 | - | Button() | label=phrases.base.save, color='success', size='', icon=None, type='submit', id=None, name='', value='', extra_classes=''; template_context gồm 9 tên ('label','color','size','icon','extra_classes','name','value','type','id') | Đúng như kết quả mong đợi | Pass |
| U160-BB-02 | label/color/size/_type: P2; icon: P3; name/value/extra_classes/_id: P1 | - | Button(label='Delete', color='danger', size='sm', _type='button', _id='del', name='action', value='delete', extra_classes='w-100', icon='trash') | Các thuộc tính đúng giá trị truyền; type=='button'; id=='del'; icon=='trash' | Đúng như kết quả mong đợi | Pass |
| U160-BB-03 | label/color/size/_type: P1; icon: P2; name/value/extra_classes/_id: P1 | class Sub(Button): icon='plus' | Sub(icon=None) | icon is None (tắt icon của class) | Đúng như kết quả mong đợi | Pass |
| U160-BB-04 | icon: P1 (subclass) | class Sub(Button): icon='plus' | Sub() | icon=='plus' | Đúng như kết quả mong đợi | Pass |
