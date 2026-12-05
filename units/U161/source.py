 672 |     def get_paginate_by(self, queryset=None):
 673 |         # When combined with ListView, MultipleObjectMixin.get_context_data()
 674 |         # calls get_paginate_by() before the table is created. Return None
 675 |         # to prevent ListView from double-paginating — the table handles it.
 676 |         # We inject page_obj from the table’s paginator in get_context_data().
 677 |         if self.table_class and not hasattr(self, "_table_page_size"):
 678 |             return None
 679 |         if saved_size := getattr(self, "_table_page_size", None):
 680 |             saved_size = self._clamp_page_size(saved_size)
 681 |         return (
 682 |             self._requested_page_size()
 683 |             or saved_size
 684 |             or getattr(self, "paginate_by", None)
 685 |             or self.DEFAULT_PAGINATION
 686 |         )
