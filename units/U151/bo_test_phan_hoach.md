# U151 · `JsonSubfieldMixin.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/mixins.py` (dòng 42–56)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U151_JsonSubfieldMixin___init.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [self] → obj (kwarg) | P1: None; P2: đối tượng model | - | không có biên số – chỉ phân hoạch |
| self.instance sẵn có | P1: có (ModelForm); P2: không có/None | - | không có biên số – chỉ phân hoạch |
| self.obj (thuộc tính) | P1: có; P2: không | - | không có biên số – chỉ phân hoạch |
| getattr(instance, path) | P1: dict chứa field; P2: dict không chứa field; P3: None | - | không có biên số – chỉ phân hoạch |
| Meta.json_fields | P1: >=1 cặp; P2: rỗng | - | số cặp: 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U151-BB-01 | obj: P1; self.instance sẵn có: P1; self.obj: P2; getattr(instance, path): P1; Meta.json_fields: P1 | Form ModelForm Event, Meta.json_fields={'show_x':'feature_flags'}; event.feature_flags={'show_x':True} | Form(instance=event) | fields['show_x'].initial=True | Đúng như kết quả mong đợi | Pass |
| U151-BB-02 | obj: P2; self.instance sẵn có: P2; getattr(instance, path): P2 | form thường (không phải ModelForm), Meta.json_fields={'show_x':'feature_flags'}; event.feature_flags={}; default() của model field trả {'show_x':False} | Form(obj=event) | self.instance is event; fields['show_x'].initial=False (lấy từ default) | Đúng như kết quả mong đợi | Pass |
| U151-BB-03 | obj: P1; self.instance sẵn có: P2; self.obj: P1; getattr(instance, path): P3 | form thường, lớp gán self.obj=event trước super().__init__; event.feature_flags=None; json_fields={'show_x':'feature_flags'} | Form() | self.instance is self.obj; fields['show_x'].initial lấy từ default() của model field | Đúng như kết quả mong đợi | Pass |
| U151-BB-04 | obj: P1; self.instance sẵn có: P2; self.obj: P2 | form thường, không obj | Form() | kỳ vọng lỗi cấu hình rõ ràng; thực tế AttributeError khi getattr(None, path) [NGHI LỖI] | XFAIL (NGHI LỖI: không báo lỗi cấu hình rõ ràng khi thiếu instance/obj) | XFAIL |
