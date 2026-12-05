 483 |     def order_handler(self, request, *args, **kwargs):
 484 |         order = request.POST.get("order")
 485 |         if order:
 486 |             reorder_queryset(self.get_queryset(), order.split(","))
 487 |         return self.list(request, *args, **kwargs)
