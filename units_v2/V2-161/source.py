 373 |     @cached_property
 374 |     def configuration_form(self):
 375 |         if not self.configurable:
 376 |             return None
 377 |         has_default_columns = self.default_columns
 378 |         has_hidden_columns = len(self.available_columns) > 0
 379 | 
 380 |         if not (has_default_columns or has_hidden_columns):
 381 |             return None
 382 | 
 383 |         return TablePreferencesForm(table=self)
