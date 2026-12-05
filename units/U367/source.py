 506 |     def _raw_score(self, value):
 507 |         return None if value is None else Decimal(f"{value:.1f}")
