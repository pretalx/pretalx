 420 |     @transaction.atomic
 421 |     def post(self, request, *args, **kwargs):
 422 |         order = request.POST.get("order", "")
 423 |         if not order:
 424 |             return HttpResponse(status=400)
 425 |         try:
 426 |             reorder_speakers(
 427 |                 self.object, role_ids=order.split(","), person=request.user, orga=True
 428 |             )
 429 |         except ValueError:
 430 |             return HttpResponse(status=400)
 431 |         return HttpResponse(status=204)
