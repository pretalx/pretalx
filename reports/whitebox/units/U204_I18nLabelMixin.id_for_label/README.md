# U204 · `I18nLabelMixin.id_for_label`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/forms/widgets.py`](../../../../src/pretalx/common/forms/widgets.py) dòng 230–241 |
| Độ phức tạp Radon (CC) | 5 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U204_I18nLabelMixin_id_for_label.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U204_I18nLabelMixin_id_for_label.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
230      def id_for_label(self, id_):
231          first = next(
232              (
233                  position
234                  for position, locale in enumerate(self.locales)
235                  if locale in self.enabled_locales
236              ),
237              None,
238          )
239          if not id_ or first is None:
240              return ""
241          return f"{id_}_{first}"
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L231–239: if not id_ or first is None"}
  B2["L240: return #quot;#quot;"]
  B3["L241: return f#quot;{id_}_{first}#quot;"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L239→L240 (Đúng) | U204-WB-01 |
| 2 | L239→L241 (Sai) | U204-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U204-WB-01 | locales=[]; enabled_locales={'en'}; id_='id_title' | expected='' ¦ assert mixin.id_for_label(id_) == expected | L239→L240 (Đúng) | Pass |
| U204-WB-02 | locales=['de', 'en']; enabled_locales={'en'}; id_='id_title' | expected='id_title_1' ¦ assert mixin.id_for_label(id_) == expected | L239→L241 (Sai) | Pass |

Test tương ứng (pytest node id):

- U204-WB-01: `Unit/bo_test_c2/test_U204_I18nLabelMixin_id_for_label.py::test_i18n_label_mixin_id_for_label[locales0-enabled_locales0-id_title-]`
- U204-WB-02: `Unit/bo_test_c2/test_U204_I18nLabelMixin_id_for_label.py::test_i18n_label_mixin_id_for_label[locales3-enabled_locales3-id_title-id_title_1]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
