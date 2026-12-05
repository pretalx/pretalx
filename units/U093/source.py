 530 |     def configure(self, request):
 531 |         columns = None
 532 |         ordering = None
 533 |         page_size = None
 534 |         # The print view (only ever accessed via HTMX) can override the
 535 |         # user’s saved column preferences.
 536 |         if request.headers.get("HX-Pretalx-Print"):
 537 |             available = set(self.columns.names())
 538 |             override_columns = [
 539 |                 c for c in request.GET.getlist("print") if c and c in available
 540 |             ]
 541 |         else:
 542 |             override_columns = []
 543 | 
 544 |         # If an ordering has been specified as a query parameter, save it as the
 545 |         # user's preferred ordering for this table.
 546 |         if request.user.is_authenticated:
 547 |             preferences = request.user.get_event_preferences(self.event)
 548 |             saved_ordering = preferences.get(f"tables.{self.name}.ordering")
 549 | 
 550 |             if new_ordering := request.GET.getlist(self.prefixed_order_by_field):
 551 |                 ordering = self._merge_ordering(new_ordering, saved_ordering)
 552 |                 if ordering := self._validate_ordering(ordering):
 553 |                     preferences.set(
 554 |                         f"tables.{self.name}.ordering", ordering, commit=True
 555 |                     )
 556 |             else:
 557 |                 # Validate saved ordering in case columns have been removed
 558 |                 # (e.g., deleted questions)
 559 |                 ordering = self._validate_ordering(saved_ordering)
 560 | 
 561 |             columns = preferences.get(f"tables.{self.name}.columns")
 562 |             page_size = preferences.get(f"tables.{self.name}.page_size")
 563 | 
 564 |         if override_columns:
 565 |             columns = override_columns
 566 |         columns = columns or self.default_columns
 567 |         self._set_columns(columns)
 568 |         self._prefetch_column_data()
 569 | 
 570 |         if ordering:
 571 |             # Apply our custom ordering that handles multi-column sorting with
 572 |             # function-based columns correctly. We modify the underlying queryset
 573 |             # directly and set _order_by for display purposes only.
 574 |             self.data.data = self._apply_ordering(self.data.data, ordering)
 575 |             self._order_by = OrderByTuple(ordering)
 576 |             self._ordering_applied = True
 577 | 
 578 |         return page_size
