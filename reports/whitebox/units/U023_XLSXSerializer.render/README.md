# U023 · `XLSXSerializer.render`

**Đã phủ đủ C2: 20/20 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/export.py`](../../../../src/pretalx/common/tables/export.py) dòng 249–331 |
| Độ phức tạp Radon (CC) | 19 |
| CFG | N = 25 nút, E = 34 cạnh |
| V(G) = số quyết định + 1 | 10 + 1 = 11 (= E − N + 2 = 34 − 25 + 2) |
| Nhánh C2 | 20/20 |
| Số test case | 1 |
| File test | [`test_U023_XLSXSerializer_render.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U023_XLSXSerializer_render.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
249      def render(self, table, file):
250          workbook = xlsxwriter.Workbook(
251              file,
252              {
253                  "constant_memory": True,
254                  "default_format_properties": {
255                      "font_name": "Calibri",  # library default
256                      "font_size": 11,  # library default
257                      "valign": "top",
258                  },
259                  "nan_inf_to_errors": True,
260                  "remove_timezone": True,
261              },
262          )
263          workbook.set_properties(
264              {"title": str(table.export_name or ""), "author": "pretalx"}
265          )
266          worksheet = workbook.add_worksheet(self.sheet_name(table.export_name))
267          worksheet.freeze_panes(1, 0)
268          worksheet.ignore_errors({"number_stored_as_text": "A1:XFD1048576"})
269          worksheet.repeat_rows(0)
270          worksheet.set_landscape()
271          worksheet.fit_to_pages(1, 0)
272          bold = workbook.add_format({"bold": True})
273          wrap = workbook.add_format({"text_wrap": True})
274          checkbox = workbook.add_format(
275              {"checkbox": True}
276          )  # pre-2024 versions show as TRUE / FALSE
277          date_formats = (
278              (
279                  dt.datetime,
280                  workbook.add_format({"num_format": "yyyy-mm-dd hh:mm"}),
281                  "%Y-%m-%d %H:%M",
282              ),
283              (dt.date, workbook.add_format({"num_format": "yyyy-mm-dd"}), "%Y-%m-%d"),
284              (dt.time, workbook.add_format({"num_format": "hh:mm"}), "%H:%M"),
285          )
286  
287          rows = table.as_values()
288          headers = [str(header) for header in next(rows)]
289          # autofit() does not work in constant_memory mode, so we track width while writing.
290          # We add 16 pixels for the filter button, like xlsxwriter does.
291          widths = {
292              col: self.text_width(header) + 16 for col, header in enumerate(headers)
293          }
294          for col, header in enumerate(headers):
295              worksheet.write_string(0, col, header, bold)
296          last_row = 0
297          for last_row, row in enumerate(rows, start=1):
298              for col, raw in enumerate(row):
299                  value = self.format_value(raw)
300                  if value is None:
301                      continue
302                  if isinstance(value, str):
303                      if not re.fullmatch(
304                          r"https?://\S+", value, re.IGNORECASE
305                      ) or worksheet.write_url(last_row, col, value):
306                          # write_url can fail for absurdly long links or too many in one sheet (65530)
307                          worksheet.write_string(
308                              last_row, col, value, wrap if "\n" in value else None
309                          )
310                      text = value
311                  elif isinstance(value, bool):
312                      worksheet.write_boolean(last_row, col, value, checkbox)
313                      text = "TRUE" if value else "FALSE"
314                  elif isinstance(value, (dt.date, dt.time)):
315                      cell_format, pattern = next(
316                          (cell_format, pattern)
317                          for value_type, cell_format, pattern in date_formats
318                          if isinstance(value, value_type)
319                      )
320                      worksheet.write_datetime(last_row, col, value, cell_format)
321                      text = value.strftime(pattern)
322                  else:
323                      worksheet.write_number(last_row, col, value)
324                      text = str(value)
325                  widths[col] = max(widths[col], self.text_width(text))
326          worksheet.autofilter(0, 0, last_row, len(headers) - 1)
327          for col, width in widths.items():
328              # 64 is the default column width. Capping at 500 to keep the table sane.
329              if width > 64:
330                  worksheet.set_column_pixels(col, col, min(width, 500))
331          workbook.close()
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L250–291: workbook = xlsxwriter.Workboo… … widths = {"]
  B2{"L294: for (col, header) in enumerate(headers)"}
  B3["L295: worksheet.write_string(0, col, header, bold)"]
  B4["L296: last_row = 0"]
  B5{"L297: for (last_row, row) in enumerate(rows, start=1)"}
  B6{"L298: for (col, raw) in enumerate(row)"}
  B7{"L299–300: if value is None"}
  B8["L301: continue"]
  B9{"L302: if isinstance(value, str)"}
  B10{"L303: if not re.fullmatch('https?://\\S+', value, re.IGNORECASE) …"}
  B11["L307: worksheet.write_string("]
  B12["L310: text = value"]
  B13{"L311: if isinstance(value, bool)"}
  B14["L312–313: worksheet.write_boolean(last_… … text = #quot;TRUE#quot; if va…"]
  B15{"L314: if isinstance(value, (dt.date, dt.time))"}
  B16["L315–321: cell_format, pattern = next( … text = value.strftime(pattern)"]
  B17["L323–324: worksheet.write_number(last_r… … text = str(value)"]
  B18["L325: widths[col] = max(widths[col], self.text_width(text))"]
  B19["L326: worksheet.autofilter(0, 0, last_row, len(headers) - 1)"]
  B20{"L327: for (col, width) in widths.items()"}
  B21{"L329: if width #gt; 64"}
  B22["L330: worksheet.set_column_pixels(col, col, min(width, 500))"]
  B23["L331: workbook.close()"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B4
  B3 --> B2
  B4 --> B5
  B5 -- lặp --> B6
  B5 -- thoát vòng lặp --> B19
  B6 -- thoát vòng lặp --> B5
  B6 -- lặp --> B7
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B6
  B9 -- Đúng --> B10
  B9 -- Sai --> B13
  B10 -- Đúng --> B11
  B10 -- Sai --> B12
  B11 --> B12
  B12 --> B18
  B13 -- Đúng --> B14
  B13 -- Sai --> B15
  B14 --> B18
  B15 -- Đúng --> B16
  B15 -- Sai --> B17
  B16 --> B18
  B17 --> B18
  B18 --> B6
  B19 --> B20
  B20 -- lặp --> B21
  B20 -- thoát vòng lặp --> B23
  B21 -- Sai --> B20
  B21 -- Đúng --> B22
  B22 --> B20
  B23 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L294→L295 (lặp) | U023-WB-01 |
| 2 | L294→L296 (thoát vòng lặp) | U023-WB-01 |
| 3 | L297→L298 (lặp) | U023-WB-01 |
| 4 | L297→L326 (thoát vòng lặp) | U023-WB-01 |
| 5 | L298→L297 (thoát vòng lặp) | U023-WB-01 |
| 6 | L298→L299 (lặp) | U023-WB-01 |
| 7 | L300→L301 (Đúng) | U023-WB-01 |
| 8 | L300→L302 (Sai) | U023-WB-01 |
| 9 | L302→L303 (Đúng) | U023-WB-01 |
| 10 | L302→L311 (Sai) | U023-WB-01 |
| 11 | L303→L307 (Đúng) | U023-WB-01 |
| 12 | L303→L310 (Sai) | U023-WB-01 |
| 13 | L311→L312 (Đúng) | U023-WB-01 |
| 14 | L311→L314 (Sai) | U023-WB-01 |
| 15 | L314→L315 (Đúng) | U023-WB-01 |
| 16 | L314→L323 (Sai) | U023-WB-01 |
| 17 | L327→L329 (lặp) | U023-WB-01 |
| 18 | L327→L331 (thoát vòng lặp) | U023-WB-01 |
| 19 | L329→L327 (Sai) | U023-WB-01 |
| 20 | L329→L330 (Đúng) | U023-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U023-WB-01 | Kịch bản dựng trong test: xlsx serializer render all cell types and url fallback | assert out.getvalue()[:2] == b"PK" | L294→L295 (lặp); L294→L296 (thoát vòng lặp); L297→L298 (lặp); L297→L326 (thoát vòng lặp); L298→L297 (thoát vòng lặp); L298→L299 (lặp); L300→L301 (Đúng); L300→L302 (Sai); L302→L303 (Đúng); L302→L311 (Sai); L303→L307 (Đúng); L303→L310 (Sai); L311→L312 (Đúng); L311→L314 (Sai); L314→L315 (Đúng); L314→L323 (Sai); L327→L329 (lặp); L327→L331 (thoát vòng lặp); L329→L327 (Sai); L329→L330 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U023-WB-01: `Unit/bo_test_c2/test_U023_XLSXSerializer_render.py::test_xlsx_serializer_render_all_cell_types_and_url_fallback`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
