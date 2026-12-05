  65 |     def get_form_initial(self):
  66 |         result = super().get_form_initial()
  67 |         for field, model in (("submission_type", SubmissionType), ("track", Track)):
  68 |             request_value = self.request.GET.get(field)
  69 |             if request_value:
  70 |                 with suppress(AttributeError, ValueError, TypeError):
  71 |                     pk = int(request_value.split("-")[0])
  72 |                     obj = model.objects.filter(event=self.request.event, pk=pk).first()
  73 |                     if obj:
  74 |                         result[field] = obj
  75 |         return result
