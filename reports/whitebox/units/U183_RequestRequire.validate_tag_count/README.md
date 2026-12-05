# U183 · `RequestRequire.validate_tag_count`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/cfp/forms.py`](../../../../src/pretalx/cfp/forms.py) dòng 218–225 |
| Độ phức tạp Radon (CC) | 6 |
| CFG | N = 4 nút, E = 4 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 4 − 4 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 1 |
| File test | [`test_U183_RequestRequire_validate_tag_count.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U183_RequestRequire_validate_tag_count.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
217      @staticmethod
218      def validate_tag_count(value, min_number, max_number):
219          count = len(value) if value else 0
220          if (min_number and min_number > count) or (max_number and max_number < count):
221              error_message = RequestRequire.get_tag_help_text("", min_number, max_number)
222              error_message += " " + str(_("You selected {count} tags.")).format(
223                  count=count
224              )
225              raise forms.ValidationError(error_message)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L219–220: if min_number and min_number #gt; count or (max_number and max…"}
  B2["L221–225: error_message = RequestRequir… … raise forms.ValidationError(e…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> EXIT
  B2 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L220→L221 (Đúng) | U183-WB-01 |
| 2 | L220→thoát hàm (Sai) | U183-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U183-WB-01 | Kịch bản dựng trong test: request require validate tag count accepts and rejects | ném forms.ValidationError | L220→L221 (Đúng); L220→thoát hàm (Sai) | Pass |

Test tương ứng (pytest node id):

- U183-WB-01: `Unit/bo_test_c2/test_U183_RequestRequire_validate_tag_count.py::test_request_require_validate_tag_count_accepts_and_rejects`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
