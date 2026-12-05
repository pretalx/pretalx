  29 | def _score_prefix(name):
  30 |     for prefix in ("score_", "independent_score_"):
  31 |         if name.startswith(prefix):
  32 |             return prefix
  33 |     return None
