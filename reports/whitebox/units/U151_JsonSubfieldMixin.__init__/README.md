# U151 · `JsonSubfieldMixin.__init__`

**Đã phủ đủ C2: 10/10 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/forms/mixins.py`](../../../../src/pretalx/common/forms/mixins.py) dòng 42–56 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 11 nút, E = 15 cạnh |
| V(G) = số quyết định + 1 | 5 + 1 = 6 (= E − N + 2 = 15 − 11 + 2) |
| Nhánh C2 | 10/10 |
| Số test case | 3 |
| File test | [`test_U151_JsonSubfieldMixin___init.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U151_JsonSubfieldMixin___init.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
42      def __init__(self, *args, **kwargs):
43          obj = kwargs.pop("obj", None)
44          super().__init__(*args, **kwargs)
45          if not getattr(self, "instance", None):
46              if obj:
47                  self.instance = obj
48              elif getattr(self, "obj", None):
49                  self.instance = self.obj
50          for field, path in self.Meta.json_fields.items():
51              data_dict = getattr(self.instance, path) or {}
52              if field in data_dict:
53                  self.fields[field].initial = data_dict.get(field)
54              else:
55                  defaults = self.instance._meta.get_field(path).default()
56                  self.fields[field].initial = defaults.get(field)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L43–45: if not getattr(self, 'instance', None)"}
  B2{"L46: if obj"}
  B3["L47: self.instance = obj"]
  B4{"L48: if getattr(self, 'obj', None)"}
  B5["L49: self.instance = self.obj"]
  B6{"L50: for (field, path) in self.Meta.json_fields.items()"}
  B7{"L51–52: if field in data_dict"}
  B8["L53: self.fields[field].initial = data_dict.get(field)"]
  B9["L55–56: defaults = self.instance._met… … self.fields[field].initial = …"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B6
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> B6
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> B6
  B6 -- lặp --> B7
  B6 -- thoát vòng lặp --> EXIT
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B6
  B9 --> B6
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L45→L46 (Đúng) | U151-WB-01, U151-WB-02, U151-WB-03 |
| 2 | L45→L50 (Sai) | U151-WB-01 |
| 3 | L46→L47 (Đúng) | U151-WB-02 |
| 4 | L46→L48 (Sai) | U151-WB-01, U151-WB-03 |
| 5 | L48→L49 (Đúng) | U151-WB-03 |
| 6 | L48→L50 (Sai) | U151-WB-01 |
| 7 | L50→L51 (lặp) | U151-WB-01, U151-WB-02, U151-WB-03 |
| 8 | L50→thoát hàm (thoát vòng lặp) | U151-WB-01, U151-WB-02, U151-WB-03 |
| 9 | L52→L53 (Đúng) | U151-WB-01, U151-WB-02 |
| 10 | L52→L55 (Sai) | U151-WB-02, U151-WB-03 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U151-WB-01 | Kịch bản dựng trong test: json subfield mixin init with existing instance and no obj | assert form.instance is instance; assert form.fields["a"].initial == "existing-a"; assert not hasattr(empty_form, "instance") | L45→L46 (Đúng); L45→L50 (Sai); L46→L48 (Sai); L48→L50 (Sai); L50→L51 (lặp); L50→thoát hàm (thoát vòng lặp); L52→L53 (Đúng) | Pass |
| U151-WB-02 | Kịch bản dựng trong test: json subfield mixin init with obj kwarg and mixed initial | assert form.instance is instance; assert form.fields["a"].initial == "saved-a"; assert form.fields["b"].initial == "default-b" | L45→L46 (Đúng); L46→L47 (Đúng); L50→L51 (lặp); L50→thoát hàm (thoát vòng lặp); L52→L53 (Đúng); L52→L55 (Sai) | Pass |
| U151-WB-03 | Kịch bản dựng trong test: json subfield mixin init with self obj and none payload | assert form.instance is instance; assert form.fields["a"].initial == "def-a"; assert form.fields["b"].initial == "def-b" | L45→L46 (Đúng); L46→L48 (Sai); L48→L49 (Đúng); L50→L51 (lặp); L50→thoát hàm (thoát vòng lặp); L52→L55 (Sai) | Pass |

Test tương ứng (pytest node id):

- U151-WB-01: `Unit/bo_test_c2/test_U151_JsonSubfieldMixin___init.py::test_json_subfield_mixin_init_with_existing_instance_and_no_obj`
- U151-WB-02: `Unit/bo_test_c2/test_U151_JsonSubfieldMixin___init.py::test_json_subfield_mixin_init_with_obj_kwarg_and_mixed_initial`
- U151-WB-03: `Unit/bo_test_c2/test_U151_JsonSubfieldMixin___init.py::test_json_subfield_mixin_init_with_self_obj_and_none_payload`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
