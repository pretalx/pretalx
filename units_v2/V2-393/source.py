 586 |     @cached_property
 587 |     def display_title_with_speakers(self):
 588 |         title = (
 589 |             f"{phrases.base.quotation_open}{self.title}{phrases.base.quotation_close}"
 590 |         )
 591 |         if not self.sorted_speakers:
 592 |             return title
 593 |         return _("{title_in_quotes} by {list_of_speakers}").format(
 594 |             title_in_quotes=title, list_of_speakers=self.display_speaker_names
 595 |         )
