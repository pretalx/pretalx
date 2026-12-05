  32 | def detect_markdown(text):
  33 |     if not text or not isinstance(text, str):
  34 |         return False
  35 | 
  36 |     return any(pattern.search(text) for pattern in _MARKDOWN_INDICATORS)
