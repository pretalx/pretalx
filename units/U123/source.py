 120 |     def filter(self, qs, value):
 121 |         sentinels = {entry for entry in value if entry in (ANSWERED, UNANSWERED)}
 122 |         concrete = [entry for entry in value if entry not in sentinels]
 123 |         base = self._answers()
 124 |         query = Q()
 125 |         if concrete:
 126 |             if self.options:
 127 |                 matching = base.filter(options__pk__in=concrete)
 128 |             else:
 129 |                 matching = base.filter(answer__in=concrete)
 130 |             query |= Q(pk__in=self._keys(matching))
 131 |         if ANSWERED in sentinels:
 132 |             answered = base.filter(Q(options__isnull=False) | ~Q(answer=""))
 133 |             query |= Q(pk__in=self._keys(answered))
 134 |         if UNANSWERED in sentinels:
 135 |             query |= ~Q(pk__in=self._keys(base))
 136 |         return qs.filter(query)
