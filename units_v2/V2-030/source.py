 376 |     def render(self, record, table, **kwargs):
 377 |         if not self.actions or not getattr(record, "pk", None):
 378 |             return ""
 379 | 
 380 |         request = getattr(table, "context", {}).get("request")
 381 |         user = getattr(table, "user", None) or getattr(request, "user", None)
 382 | 
 383 |         buttons = ""
 384 |         menu_items = ""
 385 |         danger_items = ""
 386 |         for action in self._visible_actions(record, table, user):
 387 |             url = self._get_url(action, record, request)
 388 |             label = action.get("label")
 389 |             if action.get("destructive"):
 390 |                 danger_items += self._render_menu_item(
 391 |                     action, record, url, label or action.get("title")
 392 |                 )
 393 |                 continue
 394 |             if action.get("as_button", True):
 395 |                 buttons += self._render_button(action, record, url, label)
 396 |             if action.get("in_menu", True) and (text := action.get("title") or label):
 397 |                 menu_items += self._render_menu_item(action, record, url, text)
 398 | 
 399 |         menu = ""
 400 |         if menu_items or danger_items:
 401 |             divider = "<hr>" if menu_items and danger_items else ""
 402 |             menu = self.render_component(
 403 |                 "common/ui/dropdown_menu.html",
 404 |                 {
 405 |                     "align": "sw",
 406 |                     "label": self.menu_label,
 407 |                     "caret": "",
 408 |                     "trigger_class": "table-action table-action-menu",
 409 |                     "trigger": mark_safe(  # noqa: S308  -- static icon markup
 410 |                         '<i class="fa fa-ellipsis-h"></i>'
 411 |                     ),
 412 |                     "children": mark_safe(  # noqa: S308  -- rendered by the entry component
 413 |                         f"{menu_items}{divider}{danger_items}"
 414 |                     ),
 415 |                 },
 416 |             )
 417 |         html = f'<div class="action-column">{buttons}{menu}</div>'
 418 |         return mark_safe(html)  # noqa: S308  -- built from escaped URLs and static markup
