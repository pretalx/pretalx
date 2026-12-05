 620 |     @context
 621 |     @cached_property
 622 |     def qform(self):
 623 |         return QuestionsForm(
 624 |             target="reviewer",
 625 |             event=self.request.event,
 626 |             data=(self.request.POST if self.request.method == "POST" else None),
 627 |             files=(self.request.FILES if self.request.method == "POST" else None),
 628 |             speaker=self.request.user,
 629 |             review=self.object,
 630 |             read_only=self.read_only,
 631 |         )
