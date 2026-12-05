# U143 · `CfPEditorMixin._get_ordered_field_keys`

**Đã phủ đủ C2: 8/8 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/cfp.py`](../../../../src/pretalx/orga/views/cfp.py) dòng 961–973 |
| Độ phức tạp Radon (CC) | 8 |
| CFG | N = 11 nút, E = 14 cạnh |
| V(G) = số quyết định + 1 | 4 + 1 = 5 (= E − N + 2 = 14 − 11 + 2) |
| Nhánh C2 | 8/8 |
| Số test case | 1 |
| File test | [`test_U143_CfPEditorMixin__get_ordered_field_keys.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U143_CfPEditorMixin__get_ordered_field_keys.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
961      def _get_ordered_field_keys(self, fields_config, step_fields, always_required=None):
962          always_required = always_required or set()
963          if fields_config:
964              ordered_keys = [f.get("key") for f in fields_config if f.get("key")]
965              for key in step_fields:
966                  if key not in ordered_keys:
967                      if key in always_required:
968                          ordered_keys.insert(0, key)
969                      else:
970                          ordered_keys.append(key)
971          else:
972              ordered_keys = list(step_fields)
973          return ordered_keys
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L962–963: if fields_config"}
  B2["L964: ordered_keys = [f.get(#quot;key#quot;) for f in fields_config if f.ge…"]
  B3{"L965: for key in step_fields"}
  B4{"L966: if key not in ordered_keys"}
  B5{"L967: if key in always_required"}
  B6["L968: ordered_keys.insert(0, key)"]
  B7["L970: ordered_keys.append(key)"]
  B8["L972: ordered_keys = list(step_fields)"]
  B9["L973: return ordered_keys"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B8
  B2 --> B3
  B3 -- lặp --> B4
  B3 -- thoát vòng lặp --> B9
  B4 -- Sai --> B3
  B4 -- Đúng --> B5
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B3
  B7 --> B3
  B8 --> B9
  B9 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L963→L964 (Đúng) | U143-WB-01 |
| 2 | L963→L972 (Sai) | U143-WB-01 |
| 3 | L965→L966 (lặp) | U143-WB-01 |
| 4 | L965→L973 (thoát vòng lặp) | U143-WB-01 |
| 5 | L966→L965 (Sai) | U143-WB-01 |
| 6 | L966→L967 (Đúng) | U143-WB-01 |
| 7 | L967→L968 (Đúng) | U143-WB-01 |
| 8 | L967→L970 (Sai) | U143-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U143-WB-01 | Kịch bản dựng trong test: cfp editor mixin get ordered field keys | assert mixin._get_ordered_field_keys([], ["a", "b"]) == ["a", "b"]; assert ordered == ["a", "b", "c"] | L963→L964 (Đúng); L963→L972 (Sai); L965→L966 (lặp); L965→L973 (thoát vòng lặp); L966→L965 (Sai); L966→L967 (Đúng); L967→L968 (Đúng); L967→L970 (Sai) | Pass |

Test tương ứng (pytest node id):

- U143-WB-01: `Unit/bo_test_c2/test_U143_CfPEditorMixin__get_ordered_field_keys.py::test_cfp_editor_mixin_get_ordered_field_keys`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
