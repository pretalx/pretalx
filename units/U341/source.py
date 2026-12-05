 377 | def render_markdown_plaintext(text: str) -> str:
 378 |     """Render markdown to HTML, then strip all tags to produce plain text."""
 379 |     if not text:
 380 |         return ""
 381 |     result = plaintext_cleaner().clean(markdown_engine().reset().convert(str(text)))
 382 |     return result.strip()
