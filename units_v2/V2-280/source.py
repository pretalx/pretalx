 822 |     @transaction.atomic
 823 |     def form_valid(self, form, **kwargs):
 824 |         if self.event:
 825 |             form.instance.event = self.request.event
 826 |         return super().form_valid(form, **kwargs)
