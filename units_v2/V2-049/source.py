 643 |     def clean(self, value):
 644 |         if isinstance(value, list):
 645 |             value = {"availabilities": value}
 646 |         if isinstance(value, dict):
 647 |             value = json.dumps(value)
 648 |         value = super().clean(value)
 649 |         if not value:
 650 |             # When required=True, CharField.clean() already raises before we
 651 |             # reach here, so only the not-required path is live.
 652 |             return []
 653 | 
 654 |         rawavailabilities = self._parse_availabilities_json(value)
 655 |         availabilities = []
 656 | 
 657 |         for rawavail in rawavailabilities:
 658 |             self._validate_availability(rawavail)
 659 |             availabilities.append(Availability(event_id=self.event.id, **rawavail))
 660 | 
 661 |         if not availabilities and self.required:
 662 |             raise ValidationError(
 663 |                 self.error_messages["required_availability"],
 664 |                 code="required_availability",
 665 |             )
 666 | 
 667 |         return availabilities
