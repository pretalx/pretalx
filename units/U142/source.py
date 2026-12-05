 372 | def get_used_placeholders(text):
 373 |     if not text:
 374 |         return set()
 375 |     if isinstance(text, str):
 376 |         return {element[1] for element in string.Formatter().parse(text) if element[1]}
 377 |     if getattr(text, "data", None):
 378 |         return get_used_placeholders(text.data)
 379 |     if isinstance(text, dict):
 380 |         placeholders = set()
 381 |         for lang in text.values():
 382 |             placeholders |= get_used_placeholders(lang)
 383 |         return placeholders
 384 |     return set()
