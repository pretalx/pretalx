 464 |     def post(self, request, *args, **kwargs):
 465 |         order = request.POST.get("order")
 466 |         if not order:
 467 |             return HttpResponseBadRequest("Missing order parameter")
 468 |         order = order.split(",")
 469 |         for index, pk in enumerate(order):
 470 |             option = get_object_or_404(self.object.options, pk=pk)
 471 |             option.position = index
 472 |             option.save(update_fields=["position"])
 473 |         return self.get(request, *args, **kwargs)
