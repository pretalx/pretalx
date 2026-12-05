 139 |     def _get_columns(self):
 140 |         if self.is_bound and "columns" in self.data:
 141 |             columns = self.data.getlist("columns")
 142 |         elif self.instance.pk:
 143 |             columns = list(self.instance.columns or [])
 144 |         elif self.live_table:
 145 |             columns = [
 146 |                 name for name, column in self.table.columns.items() if column.visible
 147 |             ]
 148 |         elif self.preferences:
 149 |             columns = self.preferences.get(f"tables.{self.table.name}.columns") or []
 150 |         else:
 151 |             columns = []
 152 |         if not columns:
 153 |             columns = self.table.default_export_columns
 154 |         offered = {
 155 |             name
 156 |             for name, column in self.table.columns.items()
 157 |             if name not in self.table.exempt_columns
 158 |             and not column.column.exclude_from_export
 159 |             and name != "code"
 160 |         }
 161 |         return [name for name in columns if name in offered]
