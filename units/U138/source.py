 249 |     def as_values(self, exclude_columns=None):
 250 |         exclude_columns = set(exclude_columns or ())
 251 |         columns = [c for c in self.export_columns if c.name not in exclude_columns]
 252 |         yield [_("ID"), *(column.header for column in columns)]
 253 |         for row in self.rows:
 254 |             record = row.record
 255 |             yield [
 256 |                 getattr(record, "code", None) or record.pk,
 257 |                 *(row.get_cell_value(column.name) for column in columns),
 258 |             ]
