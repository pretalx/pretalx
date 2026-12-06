# Kiểm thử Hộp đen hợp nhất — V2-017 (`HierarkeyMixin.save`)

- **File nguồn:** `src/pretalx/common/forms/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_017_HierarkeyMixin_save.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Value = cleaned_data[name] | P1: UploadedFile mới; P2: File không đổi; P3: rỗng (None/False) với FileField; P4: None với field thường; P5: giá trị khác hiện tại; P6: giá trị bằng hiện tại | — |
| File cũ trong settings | P1: có; P2: không | — |
| Default_storage.delete | P1: thành công | P2: raise OSError |
| Field có trong self.fields | P1: có; P2: không (field None) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-017-BB-01` | Phân hoạch | value = cleaned_data[name]: P1; file cũ trong settings: P1; default_storage.delete: P1; field có trong self.fields: P1 | event.settings.logo='old.png' tồn tại; Meta.hierarkey_fields=['logo'] | cleaned_data={'logo':SimpleUploadedFile('n.png',...)} | default_storage.delete('old.png') được gọi; file mới được lưu với tên từ get_new_filename; settings.logo trỏ tới file mới | Đúng như kết quả mong đợi | **Pass** |
| `V2-017-BB-02` | Phân hoạch | value = cleaned_data[name]: P1; file cũ trong settings: P2 | settings.logo chưa có | như trên | không gọi delete; settings.logo được set | Đúng như kết quả mong đợi | **Pass** |
| `V2-017-BB-03` | Phân hoạch | value = cleaned_data[name]: P2 | settings.logo='a.png' | cleaned_data={'logo':File(a.png)} | không đổi settings, không xoá | Đúng như kết quả mong đợi | **Pass** |
| `V2-017-BB-04` | Phân hoạch | value = cleaned_data[name]: P3; file cũ trong settings: P1 | field FileField, settings.logo='a.png' | cleaned_data={'logo':False} | default_storage.delete('a.png'); del settings['logo'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-017-BB-05` | Phân hoạch | value = cleaned_data[name]: P4; field có trong self.fields: P2 | hierarkey_fields có 'y' không nằm trong form.fields | cleaned_data={'y':None} | self.fields.get('y') là None nên không vào nhánh FileField; value None -> del settings['y'] (về mặc định) | Đúng như kết quả mong đợi | **Pass** |
| `V2-017-BB-06` | Phân hoạch | value = cleaned_data[name]: P5 | settings.x='abc' | cleaned_data={'x':'xyz'} | settings.set('x','xyz') | Đúng như kết quả mong đợi | **Pass** |
| `V2-017-BB-07` | Phân hoạch | value = cleaned_data[name]: P6 | settings.x='abc' | cleaned_data={'x':'abc'} | không gọi settings.set | Đúng như kết quả mong đợi | **Pass** |
| `V2-017-BB-08` | Phân hoạch | default_storage.delete: P2 | event.settings.logo='old.png' tồn tại; default_storage.delete raise OSError | UploadedFile mới | logger.exception('Deleting file %s failed.') ; vẫn lưu file mới | Đúng như kết quả mong đợi | **Pass** |
