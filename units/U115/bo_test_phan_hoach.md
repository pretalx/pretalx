# U115 · `EnhancedSelectMixin.create_option` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 311–328)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U115_EnhancedSelectMixin_create_option.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| value | P1: ModelChoiceIteratorValue có .instance; P2: giá trị thường (str/int); P3: falsy ('') | - | không có biên số – chỉ phân hoạch |
| description_field | P1: None; P2: tên thuộc tính có giá trị; P3: tên thuộc tính rỗng/None | - | không có biên số – chỉ phân hoạch |
| color_field | P1: None; P2: tên thuộc tính (str); P3: callable | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U115-BB-01 | value: P1; description_field: P2; color_field: P2 | EnhancedSelect(description_field='description', color_field='color'); instance.description='Mô tả', instance.color='#ff0000' | create_option('f', ModelChoiceIteratorValue(1, instance), 'L', False, 0) | option['attrs']['data-description']='Mô tả'; option['attrs']['data-color']='#ff0000' | Đúng như kết quả mong đợi | Pass |
| U115-BB-02 | value: P1; description_field: P3; color_field: P1 | EnhancedSelect(description_field='description', color_field=None); instance.description='' | create_option('f', ModelChoiceIteratorValue(1, instance), 'L', False, 0) | không có key data-description và data-color | Đúng như kết quả mong đợi | Pass |
| U115-BB-03 | value: P2; description_field: P1; color_field: P3 | description_field=None; color_field=lambda v: 'red' if v=='a' else None | value='a' | option['attrs']['data-color']='red' | Đúng như kết quả mong đợi | Pass |
| U115-BB-04 | value: P3; color_field: P3 | color_field=lambda v: 'x' | value='' | option['attrs']['data-color']='x' | Đúng như kết quả mong đợi | Pass |
| U115-BB-05 | value: P1; color_field: P3 | color_field là callable, value có instance | value=ModelChoiceIteratorValue | kỳ vọng data-color=color_field(value); thực tế TypeError (getattr với tên không phải str) [NGHI LỖI] | XFAIL (NGHI LỖI: color_field là callable gây TypeError khi value có instance) | XFAIL |
