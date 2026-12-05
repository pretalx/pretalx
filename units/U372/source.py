 421 |     @context
 422 |     @cached_property
 423 |     def scores_formset(self):
 424 |         formset_class = inlineformset_factory(
 425 |             Event,
 426 |             ReviewScoreCategory,
 427 |             form=ReviewScoreCategoryForm,
 428 |             formset=I18nEventFormSet,
 429 |             can_delete=True,
 430 |             extra=0,
 431 |         )
 432 |         return formset_class(
 433 |             self.request.POST if self.request.method == "POST" else None,
 434 |             queryset=ReviewScoreCategory.objects.filter(event=self.request.event)
 435 |             .select_related("event")
 436 |             .prefetch_related("scores"),
 437 |             event=self.request.event,
 438 |             prefix="scores",
 439 |         )
