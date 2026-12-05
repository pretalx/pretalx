# U070 · `HierarkeyMixin.save` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/mixins.py` (dòng 113–147)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U070_HierarkeyMixin_save.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [self] → value = cleaned_data[name] | P1: UploadedFile mới; P2: File không đổi; P3: rỗng (None/False) với FileField; P4: None với field thường; P5: giá trị khác hiện tại; P6: giá trị bằng hiện tại | - | không có biên số – chỉ phân hoạch |
| file cũ trong settings | P1: có; P2: không | - | không có biên số – chỉ phân hoạch |
| default_storage.delete | P1: thành công | P2: raise OSError | không có biên số – chỉ phân hoạch |
| Input [self] → field có trong self.fields | P1: có; P2: không (field None) | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U070-BB-01 | value = cleaned_data[name]: P1; file cũ trong settings: P1; default_storage.delete: P1; field có trong self.fields: P1 | event.settings.logo='old.png' tồn tại; Meta.hierarkey_fields=['logo'] | cleaned_data={'logo':SimpleUploadedFile('n.png',...)} | default_storage.delete('old.png') được gọi; file mới được lưu với tên từ get_new_filename; settings.logo trỏ tới file mới | Đúng như kết quả mong đợi | Pass |
| U070-BB-02 | value = cleaned_data[name]: P1; file cũ trong settings: P2 | settings.logo chưa có | như trên | không gọi delete; settings.logo được set | Đúng như kết quả mong đợi | Pass |
| U070-BB-03 | value = cleaned_data[name]: P2 | settings.logo='a.png' | cleaned_data={'logo':File(a.png)} | không đổi settings, không xoá | Đúng như kết quả mong đợi | Pass |
| U070-BB-04 | value = cleaned_data[name]: P3; file cũ trong settings: P1 | field FileField, settings.logo='a.png' | cleaned_data={'logo':False} | default_storage.delete('a.png'); del settings['logo'] | Đúng như kết quả mong đợi | Pass |
| U070-BB-05 | value = cleaned_data[name]: P4; field có trong self.fields: P2 | hierarkey_fields có 'y' không nằm trong form.fields | cleaned_data={'y':None} | self.fields.get('y') là None nên không vào nhánh FileField; value None -> del settings['y'] (về mặc định) | Đúng như kết quả mong đợi | Pass |
| U070-BB-06 | value = cleaned_data[name]: P5 | settings.x='abc' | cleaned_data={'x':'xyz'} | settings.set('x','xyz') | Đúng như kết quả mong đợi | Pass |
| U070-BB-07 | value = cleaned_data[name]: P6 | settings.x='abc' | cleaned_data={'x':'abc'} | không gọi settings.set | Đúng như kết quả mong đợi | Pass |
| U070-BB-08 | default_storage.delete: P2 | event.settings.logo='old.png' tồn tại; default_storage.delete raise OSError | UploadedFile mới | logger.exception('Deleting file %s failed.') ; vẫn lưu file mới | Đúng như kết quả mong đợi | Pass |
