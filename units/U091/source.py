 385 |     def _set_columns(self, selected_columns):
 386 |         available_column_names = self.columns.names()
 387 |         valid_selected_columns = [
 388 |             c
 389 |             for c in selected_columns
 390 |             if c in available_column_names
 391 |             and (self.for_export or not self._is_export_only(c))
 392 |         ]
 393 |         visible_columns = [*valid_selected_columns, *self.exempt_columns]
 394 | 
 395 |         for column_name in available_column_names:
 396 |             if column_name in visible_columns:
 397 |                 self.columns.show(column_name)
 398 |             else:
 399 |                 self.columns.hide(column_name)
 400 | 
 401 |         # Rearrange the sequence to list selected columns first, followed by all remaining columns
 402 |         self.sequence = [
 403 |             *valid_selected_columns,
 404 |             *[c for c in available_column_names if c not in valid_selected_columns],
 405 |         ]
 406 | 
 407 |         if "pk" in self.sequence:
 408 |             self.sequence.remove("pk")
 409 |             self.sequence.insert(0, "pk")
 410 |         if "actions" in self.sequence:
 411 |             self.sequence.remove("actions")
 412 |             self.sequence.append("actions")
 413 |         self.__dict__.pop("export_columns", None)
