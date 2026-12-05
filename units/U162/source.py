 712 |     def get_table_pagination(self, table):
 713 |         # We never paginate when drag-sorting a table or when printing
 714 |         if getattr(table, "is_dragsort", False):
 715 |             return False
 716 |         if self.request.GET.get("paginate") == "0" and self.is_table_print:
 717 |             return False
 718 |         paginate = super().get_table_pagination(table)
 719 |         if (
 720 |             paginate
 721 |             and self.request.user.is_authenticated
 722 |             and (size := self._requested_page_size())
 723 |         ):
 724 |             preferences = self.request.user.get_event_preferences(
 725 |                 getattr(table, "event", None)
 726 |             )
 727 |             preferences.set(f"tables.{table.name}.page_size", size, commit=True)
 728 |         return paginate
