# U271 · `add_attribute` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 28–33)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U271_add_attribute.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| attrs | P1: None; P2: {} ; P3: dict có key attr | - | không có biên số – chỉ phân hoạch |
| attrs[attr] hiện tại | P1: chuỗi có giá trị; P2: None; P3: chuỗi có khoảng trắng hai đầu | - | không có biên số – chỉ phân hoạch |
| css_class | P1: chuỗi không rỗng; P2: '' | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U271-BB-01 | attrs: P1; css_class: P1 | - | attrs=None, attr='class', css_class='b' | {'class':'b'} | Đúng như kết quả mong đợi | Pass |
| U271-BB-02 | attrs: P2 | - | attrs={}, 'class', 'b' | {'class':'b'} (dict mới, dict truyền vào không đổi) | Đúng như kết quả mong đợi | Pass |
| U271-BB-03 | attrs: P3; attrs[attr] hiện tại: P1; css_class: P1 | - | attrs={'class':'a'}, 'class', 'b' | {'class':'a b'}; dict truyền vào bị sửa trực tiếp (cùng object) | Đúng như kết quả mong đợi | Pass |
| U271-BB-04 | attrs: P3; attrs[attr] hiện tại: P2 | - | attrs={'class':None}, 'class','b' | {'class':'b'} | Đúng như kết quả mong đợi | Pass |
| U271-BB-05 | attrs: P3; attrs[attr] hiện tại: P3; css_class: P2 | - | attrs={'class':'  a  '}, attr='class', css_class='' | {'class':'a'} | Đúng như kết quả mong đợi | Pass |
