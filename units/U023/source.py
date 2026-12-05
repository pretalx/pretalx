 249 |     def render(self, table, file):
 250 |         workbook = xlsxwriter.Workbook(
 251 |             file,
 252 |             {
 253 |                 "constant_memory": True,
 254 |                 "default_format_properties": {
 255 |                     "font_name": "Calibri",  # library default
 256 |                     "font_size": 11,  # library default
 257 |                     "valign": "top",
 258 |                 },
 259 |                 "nan_inf_to_errors": True,
 260 |                 "remove_timezone": True,
 261 |             },
 262 |         )
 263 |         workbook.set_properties(
 264 |             {"title": str(table.export_name or ""), "author": "pretalx"}
 265 |         )
 266 |         worksheet = workbook.add_worksheet(self.sheet_name(table.export_name))
 267 |         worksheet.freeze_panes(1, 0)
 268 |         worksheet.ignore_errors({"number_stored_as_text": "A1:XFD1048576"})
 269 |         worksheet.repeat_rows(0)
 270 |         worksheet.set_landscape()
 271 |         worksheet.fit_to_pages(1, 0)
 272 |         bold = workbook.add_format({"bold": True})
 273 |         wrap = workbook.add_format({"text_wrap": True})
 274 |         checkbox = workbook.add_format(
 275 |             {"checkbox": True}
 276 |         )  # pre-2024 versions show as TRUE / FALSE
 277 |         date_formats = (
 278 |             (
 279 |                 dt.datetime,
 280 |                 workbook.add_format({"num_format": "yyyy-mm-dd hh:mm"}),
 281 |                 "%Y-%m-%d %H:%M",
 282 |             ),
 283 |             (dt.date, workbook.add_format({"num_format": "yyyy-mm-dd"}), "%Y-%m-%d"),
 284 |             (dt.time, workbook.add_format({"num_format": "hh:mm"}), "%H:%M"),
 285 |         )
 286 | 
 287 |         rows = table.as_values()
 288 |         headers = [str(header) for header in next(rows)]
 289 |         # autofit() does not work in constant_memory mode, so we track width while writing.
 290 |         # We add 16 pixels for the filter button, like xlsxwriter does.
 291 |         widths = {
 292 |             col: self.text_width(header) + 16 for col, header in enumerate(headers)
 293 |         }
 294 |         for col, header in enumerate(headers):
 295 |             worksheet.write_string(0, col, header, bold)
 296 |         last_row = 0
 297 |         for last_row, row in enumerate(rows, start=1):
 298 |             for col, raw in enumerate(row):
 299 |                 value = self.format_value(raw)
 300 |                 if value is None:
 301 |                     continue
 302 |                 if isinstance(value, str):
 303 |                     if not re.fullmatch(
 304 |                         r"https?://\S+", value, re.IGNORECASE
 305 |                     ) or worksheet.write_url(last_row, col, value):
 306 |                         # write_url can fail for absurdly long links or too many in one sheet (65530)
 307 |                         worksheet.write_string(
 308 |                             last_row, col, value, wrap if "\n" in value else None
 309 |                         )
 310 |                     text = value
 311 |                 elif isinstance(value, bool):
 312 |                     worksheet.write_boolean(last_row, col, value, checkbox)
 313 |                     text = "TRUE" if value else "FALSE"
 314 |                 elif isinstance(value, (dt.date, dt.time)):
 315 |                     cell_format, pattern = next(
 316 |                         (cell_format, pattern)
 317 |                         for value_type, cell_format, pattern in date_formats
 318 |                         if isinstance(value, value_type)
 319 |                     )
 320 |                     worksheet.write_datetime(last_row, col, value, cell_format)
 321 |                     text = value.strftime(pattern)
 322 |                 else:
 323 |                     worksheet.write_number(last_row, col, value)
 324 |                     text = str(value)
 325 |                 widths[col] = max(widths[col], self.text_width(text))
 326 |         worksheet.autofilter(0, 0, last_row, len(headers) - 1)
 327 |         for col, width in widths.items():
 328 |             # 64 is the default column width. Capping at 500 to keep the table sane.
 329 |             if width > 64:
 330 |                 worksheet.set_column_pixels(col, col, min(width, 500))
 331 |         workbook.close()
