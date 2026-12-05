 484 |     def _get_pending_option_count(self):
 485 |         current = self.instance.options.count() if self.instance.pk else 0
 486 |         if uploaded := self.cleaned_data.get("options"):
 487 |             if self.cleaned_data.get("options_replace"):
 488 |                 return len(uploaded)
 489 |             return current + len(uploaded)
 490 |         if self.option_formset is None or not self.option_formset.is_valid():
 491 |             return current
 492 |         return sum(
 493 |             1
 494 |             for option_data in self.option_formset.cleaned_data
 495 |             if option_data.get("answer") and not option_data.get("DELETE")
 496 |         )
