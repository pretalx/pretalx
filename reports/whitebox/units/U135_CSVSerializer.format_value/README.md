# U135 · `CSVSerializer.format_value`

**Đã phủ đủ C2: 10/10 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/export.py`](../../../../src/pretalx/common/tables/export.py) dòng 136–148 |
| Độ phức tạp Radon (CC) | 8 |
| CFG | N = 13 nút, E = 17 cạnh |
| V(G) = số quyết định + 1 | 5 + 1 = 6 (= E − N + 2 = 17 − 13 + 2) |
| Nhánh C2 | 10/10 |
| Số test case | 1 |
| File test | [`test_U135_CSVSerializer_format_value.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U135_CSVSerializer_format_value.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
136      def format_value(self, value):
137          if value is None:
138              return ""
139          if isinstance(value, bool):
140              return str(_("Yes") if value else _("No"))
141          if isinstance(value, (list, tuple, set)):
142              delimiter = LIST_DELIMITERS.get(self.options.get("list_delimiter"), "\n")
143              return delimiter.join(self.format_value(entry) for entry in value)
144          if isinstance(value, dt.datetime):
145              return _localize_datetime(value).isoformat()
146          if isinstance(value, (dt.date, dt.time)):
147              return value.isoformat()
148          return str(value)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L137: if value is None"}
  B2["L138: return #quot;#quot;"]
  B3{"L139: if isinstance(value, bool)"}
  B4["L140: return str(_(#quot;Yes#quot;) if value else _(#quot;No#quot;))"]
  B5{"L141: if isinstance(value, (list, tuple, set))"}
  B6["L142–143: delimiter = LIST_DELIMITERS.g… … return delimiter.join(self.fo…"]
  B7{"L144: if isinstance(value, dt.datetime)"}
  B8["L145: return _localize_datetime(value).isoformat()"]
  B9{"L146: if isinstance(value, (dt.date, dt.time))"}
  B10["L147: return value.isoformat()"]
  B11["L148: return str(value)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> EXIT
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> EXIT
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> EXIT
  B11 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L137→L138 (Đúng) | U135-WB-01 |
| 2 | L137→L139 (Sai) | U135-WB-01 |
| 3 | L139→L140 (Đúng) | U135-WB-01 |
| 4 | L139→L141 (Sai) | U135-WB-01 |
| 5 | L141→L142 (Đúng) | U135-WB-01 |
| 6 | L141→L144 (Sai) | U135-WB-01 |
| 7 | L144→L145 (Đúng) | U135-WB-01 |
| 8 | L144→L146 (Sai) | U135-WB-01 |
| 9 | L146→L147 (Đúng) | U135-WB-01 |
| 10 | L146→L148 (Sai) | U135-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U135-WB-01 | Kịch bản dựng trong test: csv serializer format value branches | assert ser.format_value(None) == ""; assert ser.format_value(True) == "Yes"; assert ser.format_value(False) == "No"; … (+6 assert) | L137→L138 (Đúng); L137→L139 (Sai); L139→L140 (Đúng); L139→L141 (Sai); L141→L142 (Đúng); L141→L144 (Sai); L144→L145 (Đúng); L144→L146 (Sai); L146→L147 (Đúng); L146→L148 (Sai) | Pass |

Test tương ứng (pytest node id):

- U135-WB-01: `Unit/bo_test_c2/test_U135_CSVSerializer_format_value.py::test_csv_serializer_format_value_branches`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
