 184 |     def render(self, table, file):
 185 |         names = table.export_column_names()
 186 |         rows = table.as_values()
 187 |         next(rows)
 188 |         with text_writer(file) as text:
 189 |             text.write("[")
 190 |             empty = True
 191 |             for row in rows:
 192 |                 data = dict(
 193 |                     zip(names, (self.format_value(value) for value in row), strict=True)
 194 |                 )
 195 |                 text.write("\n" if empty else ",\n")
 196 |                 text.write(
 197 |                     textwrap.indent(
 198 |                         json.dumps(data, cls=I18nJSONEncoder, indent=2), "  "
 199 |                     )
 200 |                 )
 201 |                 empty = False
 202 |             text.write("]" if empty else "\n]")
