 343 |     def filter(self, qs, value):
 344 |         low, high = value
 345 |         if low:
 346 |             qs = qs.filter(review_count__gte=low)
 347 |         if high is not None and high < self.max_count:
 348 |             qs = qs.filter(review_count__lte=high)
 349 |         return qs
