 131 |     def _anonymisable(self, record, attribute):
 132 |         if not self.can_view_speakers and record.is_anonymised:
 133 |             return record.get_anonymised(attribute)
 134 |         return getattr(record, attribute)
