 575 |     @cached_property
 576 |     def _formset(self):
 577 |         if not self._resources_enabled:
 578 |             return None
 579 |         formset_class = inlineformset_factory(
 580 |             Submission,
 581 |             Resource,
 582 |             form=ResourceForm,
 583 |             formset=BaseModelFormSet,
 584 |             can_delete=True,
 585 |             extra=0,
 586 |         )
 587 |         return formset_class(
 588 |             self.request.POST if self.request.method == "POST" else None,
 589 |             files=self.request.FILES if self.request.method == "POST" else None,
 590 |             queryset=(
 591 |                 self.submission.resources.all()
 592 |                 if self.submission
 593 |                 else Resource.objects.none()
 594 |             ),
 595 |             prefix="resource",
 596 |         )
