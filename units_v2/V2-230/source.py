 437 |     @context
 438 |     @cached_property
 439 |     def formset(self):
 440 |         if not self._resources_enabled:
 441 |             return None
 442 |         formset_class = inlineformset_factory(
 443 |             Submission,
 444 |             Resource,
 445 |             form=ResourceForm,
 446 |             formset=BaseModelFormSet,
 447 |             can_delete=True,
 448 |             extra=0,
 449 |         )
 450 |         submission = self.object
 451 |         return formset_class(
 452 |             self.request.POST if self.request.method == "POST" else None,
 453 |             files=self.request.FILES if self.request.method == "POST" else None,
 454 |             queryset=(
 455 |                 submission.resources.select_related("submission__event")
 456 |                 if submission
 457 |                 else Resource.objects.none()
 458 |             ),
 459 |             prefix="resource",
 460 |         )
