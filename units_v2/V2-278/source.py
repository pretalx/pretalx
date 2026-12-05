 744 |     def get_context_data(self, **kwargs):
 745 |         context = super().get_context_data(**kwargs)
 746 |         if (
 747 |             (table := context.get("table"))
 748 |             and hasattr(table, "page")
 749 |             and table.page is not None
 750 |         ):
 751 |             context["page_obj"] = table.page
 752 |             context["paginator"] = table.paginator
 753 |             context["is_paginated"] = table.page.has_other_pages()
 754 |         return context
