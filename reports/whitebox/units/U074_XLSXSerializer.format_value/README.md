# U074 · `XLSXSerializer.format_value`

**Đã phủ đủ C2: 8/8 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/export.py`](../../../../src/pretalx/common/tables/export.py) dòng 226–247 |
| Độ phức tạp Radon (CC) | 12 |
| CFG | N = 11 nút, E = 14 cạnh |
| V(G) = số quyết định + 1 | 4 + 1 = 5 (= E − N + 2 = 14 − 11 + 2) |
| Nhánh C2 | 8/8 |
| Số test case | 1 |
| File test | [`test_U074_XLSXSerializer_format_value.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U074_XLSXSerializer_format_value.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
226      def format_value(self, value):
227          if isinstance(value, (list, tuple, set)):
228              delimiter = LIST_DELIMITERS.get(self.options.get("list_delimiter"), "\n")
229              entries = (
230                  str(_("Yes") if entry else _("No"))
231                  if isinstance(entry, bool)
232                  else self.format_value(entry)
233                  for entry in value
234              )
235              return delimiter.join(
236                  "" if entry is None else str(entry) for entry in entries
237              )
238          if isinstance(value, dt.datetime):
239              value = _localize_datetime(value)
240          if isinstance(value, dt.date) and value.year < 1900:
241              # Excel cannot show dates before 1900 and renders them as ###.
242              return value.isoformat()
243          if value is None or isinstance(
244              value, (bool, int, float, Decimal, dt.date, dt.time)
245          ):
246              return value
247          return str(value)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L227: if isinstance(value, (list, tuple, set))"}
  B2["L228–235: delimiter = LIST_DELIMITERS.g… … return delimiter.join("]
  B3{"L238: if isinstance(value, dt.datetime)"}
  B4["L239: value = _localize_datetime(value)"]
  B5{"L240: if isinstance(value, dt.date) and value.year #lt; 1900"}
  B6["L242: return value.isoformat()"]
  B7{"L243: if value is None or isinstance(value, (bool, int, float, De…"}
  B8["L246: return value"]
  B9["L247: return str(value)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> EXIT
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> EXIT
  B9 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L227→L228 (Đúng) | U074-WB-01 |
| 2 | L227→L238 (Sai) | U074-WB-01 |
| 3 | L238→L239 (Đúng) | U074-WB-01 |
| 4 | L238→L240 (Sai) | U074-WB-01 |
| 5 | L240→L242 (Đúng) | U074-WB-01 |
| 6 | L240→L243 (Sai) | U074-WB-01 |
| 7 | L243→L246 (Đúng) | U074-WB-01 |
| 8 | L243→L247 (Sai) | U074-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U074-WB-01 | Kịch bản dựng trong test: xlsx serializer format value branches | assert ser.format_value([True, False, None, "x"]) == "Yes, No, , x"; assert ser.format_value(aware_dt) == timezone.localtime(aware_dt); assert ser.format_value(old_date) == "1899-12-31"; … (+6 assert) | L227→L228 (Đúng); L227→L238 (Sai); L238→L239 (Đúng); L238→L240 (Sai); L240→L242 (Đúng); L240→L243 (Sai); L243→L246 (Đúng); L243→L247 (Sai) | Pass |

Test tương ứng (pytest node id):

- U074-WB-01: `Unit/bo_test_c2/test_U074_XLSXSerializer_format_value.py::test_xlsx_serializer_format_value_branches`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
