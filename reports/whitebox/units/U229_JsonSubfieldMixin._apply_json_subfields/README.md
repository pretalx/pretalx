# U229 · `JsonSubfieldMixin._apply_json_subfields`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/forms/mixins.py`](../../../../src/pretalx/common/forms/mixins.py) dòng 58–67 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 8 nút, E = 9 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 9 − 8 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 1 |
| File test | [`test_U229_JsonSubfieldMixin__apply_json_subfields.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U229_JsonSubfieldMixin__apply_json_subfields.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
58      def _apply_json_subfields(self):
59          touched_paths = set()
60          for field, path in self.Meta.json_fields.items():
61              if field not in self.cleaned_data:
62                  continue
63              data_dict = getattr(self.instance, path, None) or {}
64              data_dict[field] = self.cleaned_data.get(field)
65              setattr(self.instance, path, data_dict)
66              touched_paths.add(path)
67          return touched_paths
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L59: touched_paths = set()"]
  B2{"L60: for (field, path) in self.Meta.json_fields.items()"}
  B3{"L61: if field not in self.cleaned_data"}
  B4["L62: continue"]
  B5["L63–66: data_dict = getattr(self.inst… … touched_paths.add(path)"]
  B6["L67: return touched_paths"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B6
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B2
  B5 --> B2
  B6 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L60→L61 (lặp) | U229-WB-01 |
| 2 | L60→L67 (thoát vòng lặp) | U229-WB-01 |
| 3 | L61→L62 (Đúng) | U229-WB-01 |
| 4 | L61→L63 (Sai) | U229-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U229-WB-01 | Kịch bản dựng trong test: json subfield mixin apply json subfields | assert touched == {"payload"}; assert instance.payload == {"a": "new-a"} | L60→L61 (lặp); L60→L67 (thoát vòng lặp); L61→L62 (Đúng); L61→L63 (Sai) | Pass |

Test tương ứng (pytest node id):

- U229-WB-01: `Unit/bo_test_c2/test_U229_JsonSubfieldMixin__apply_json_subfields.py::test_json_subfield_mixin_apply_json_subfields`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
