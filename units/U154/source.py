 330 |     def _render_button(self, action, record, url, label):
 331 |         extra_class, extra_attrs = self._get_attrs(action, record)
 332 |         if label:
 333 |             css_class = f"btn btn-sm btn-{action['color']}{extra_class}"
 334 |         else:
 335 |             css_class = f"table-action{extra_class}"
 336 |         title = action.get("title")
 337 |         title_attrs = ""
 338 |         if title:
 339 |             title = escape(title)
 340 |             if label:
 341 |                 title_attrs = f' title="{title}"'
 342 |             else:
 343 |                 title_attrs = (
 344 |                     f' aria-label="{title}" data-toggle="tooltip"'
 345 |                     f' data-tooltip="{title}" data-placement="left"'
 346 |                 )
 347 |         inner = get_icon(action["icon"]) if action.get("icon") else ""
 348 |         if label:
 349 |             inner += escape(label)
 350 |         # extra_attrs is column configuration, so it doesn't need escaping
 351 |         attrs = f'class="{escape(css_class)}"{title_attrs}{extra_attrs}'
 352 |         if url is None:
 353 |             return f'<button type="button" {attrs}>{inner}</button>'
 354 |         return f'<a href="{escape(url)}" {attrs}>{inner}</a>'
