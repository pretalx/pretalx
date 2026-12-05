 277 | @cache
 278 | def markdown_engine():
 279 |     """Return the shared ``markdown.Markdown`` instance. Inline because
 280 |     importing Markdown is slow.
 281 | 
 282 |     The Markdown instance is stateful, you must call .reset() before
 283 |     calling .convert()."""
 284 |     import markdown  # noqa: PLC0415 -- slow import
 285 | 
 286 |     class StrikeThroughExtension(markdown.Extension):
 287 |         def extendMarkdown(self, md):
 288 |             md.inlinePatterns.register(
 289 |                 markdown.inlinepatterns.SimpleTagPattern(STRIKETHROUGH_RE, "del"),
 290 |                 "strikethrough",
 291 |                 200,
 292 |             )
 293 | 
 294 |     class BreaklessListPreprocessor(markdown.preprocessors.Preprocessor):
 295 |         """Insert a blank line before a list.
 296 | 
 297 |         Python-Markdown is committed to matching Markdown.pl rather
 298 |         de-facto standards like CommonMark, GHFM etc. Requiring an
 299 |         empty line before lists is a super common footgun, so we insert
 300 |         an empty line when we infer (see regex comment) that the user
 301 |         intended to start a list."""
 302 | 
 303 |         def run(self, lines):
 304 |             new_lines = []
 305 |             previous_was_list_item = False
 306 |             for line in lines:
 307 |                 if LIST_INTERRUPT_RE.match(line):
 308 |                     # Only inserting before the first list item so that
 309 |                     # a tight list remains tight.
 310 |                     if not previous_was_list_item:
 311 |                         new_lines.append("")
 312 |                     previous_was_list_item = True
 313 |                 elif not line.strip():
 314 |                     previous_was_list_item = False
 315 |                 new_lines.append(line)
 316 |             return new_lines
 317 | 
 318 |     class BreaklessListExtension(markdown.Extension):
 319 |         def extendMarkdown(self, md):
 320 |             md.preprocessors.register(
 321 |                 # Low priority chosen to not accidentally put lists in
 322 |                 # fenced code blocks.
 323 |                 BreaklessListPreprocessor(md),
 324 |                 "breakless_lists",
 325 |                 6,
 326 |             )
 327 | 
 328 |     return markdown.Markdown(
 329 |         extensions=[
 330 |             "markdown.extensions.nl2br",
 331 |             "markdown.extensions.sane_lists",
 332 |             "markdown.extensions.tables",
 333 |             "markdown.extensions.fenced_code",
 334 |             "markdown.extensions.codehilite",
 335 |             "markdown.extensions.md_in_html",
 336 |             StrikeThroughExtension(),
 337 |             BreaklessListExtension(),
 338 |         ]
 339 |     )
