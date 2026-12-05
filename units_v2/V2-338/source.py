  89 |     @context
  90 |     @cached_property
  91 |     def table_picker_form(self):
  92 |         if self.export_table_class:
  93 |             return None
  94 |         return TablePickerForm(choices=self.export_table_choices)
