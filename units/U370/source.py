 249 |     @cached_property
 250 |     def target_tables(self):
 251 |         return {slug: self._build_table(slug) for slug in self.list_target_slugs}
