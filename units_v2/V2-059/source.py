  88 | def render_diff(old_value, new_value, threshold=None, markdown=True):
  89 |     """
  90 |     Render a diff between old and new values.
  91 | 
  92 |     Returns:
  93 |         dict with:
  94 |         - is_diff: bool indicating if diff was applied
  95 |         - old: original old value (if not diff)
  96 |         - new: original new value (if not diff)
  97 |         - old_html: rendered HTML for old value (if diff)
  98 |         - new_html: rendered HTML for new value (if diff)
  99 |     """
 100 |     old_str = str(old_value) if old_value is not None else ""
 101 |     new_str = str(new_value) if new_value is not None else ""
 102 | 
 103 |     should_diff = (
 104 |         isinstance(old_value, (str, type(None)))
 105 |         and isinstance(new_value, (str, type(None)))
 106 |         and old_value
 107 |         and new_value
 108 |         and (not threshold or (len(old_str) >= threshold or len(new_str) >= threshold))
 109 |     )
 110 | 
 111 |     if not should_diff:
 112 |         result = {"is_diff": False}
 113 |         if not markdown:
 114 |             return result
 115 |         if detect_markdown(old_value):
 116 |             result["old_html"] = mark_safe(render_markdown(old_value))  # noqa: S308  -- render_markdown sanitises
 117 |         if detect_markdown(new_value):
 118 |             result["new_html"] = mark_safe(render_markdown(new_value))  # noqa: S308  -- render_markdown sanitises
 119 |         return result
 120 | 
 121 |     # Calculate word-level diff
 122 |     dmp = diff_match_patch()
 123 |     (old_chars, new_chars), token_array = _tokens_to_chars(old_str, new_str)
 124 |     diffs = dmp.diff_main(old_chars, new_chars, False)
 125 |     dmp.diff_cleanupSemantic(diffs)
 126 | 
 127 |     # Generate HTML for old and new versions
 128 |     old_html_parts = []
 129 |     new_html_parts = []
 130 |     old_line_start = new_line_start = True
 131 |     for op, chars in diffs:
 132 |         text = "".join(token_array[ord(char)] for char in chars)
 133 |         match op:
 134 |             case diff_match_patch.DIFF_DELETE:
 135 |                 old_html_parts.append(_render_change("del", text, old_line_start))
 136 |                 old_line_start = text.endswith("\n")
 137 |             case diff_match_patch.DIFF_INSERT:
 138 |                 new_html_parts.append(_render_change("ins", text, new_line_start))
 139 |                 new_line_start = text.endswith("\n")
 140 |             case _:
 141 |                 old_html_parts.append(escape(text))
 142 |                 new_html_parts.append(escape(text))
 143 |                 old_line_start = new_line_start = text.endswith("\n")
 144 | 
 145 |     old_html = "".join(old_html_parts)
 146 |     new_html = "".join(new_html_parts)
 147 |     if markdown and (detect_markdown(old_str) or detect_markdown(new_str)):
 148 |         old_html = render_markdown(old_html)
 149 |         new_html = render_markdown(new_html)
 150 | 
 151 |     return {
 152 |         "is_diff": True,
 153 |         "old_html": mark_safe(old_html),  # noqa: S308  -- built from escape() and render_markdown
 154 |         "new_html": mark_safe(new_html),  # noqa: S308  -- built from escape() and render_markdown
 155 |     }
