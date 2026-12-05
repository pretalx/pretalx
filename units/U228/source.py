 574 |     def _parse_availabilities_json(self, jsonavailabilities):
 575 |         try:
 576 |             rawdata = json.loads(jsonavailabilities)
 577 |         except ValueError as e:
 578 |             raise ValidationError(
 579 |                 self.error_messages["invalid_json"],
 580 |                 code="invalid_json",
 581 |                 params={"error": e},
 582 |             ) from None
 583 |         if not isinstance(rawdata, dict):
 584 |             raise ValidationError(
 585 |                 self.error_messages["invalid_format"],
 586 |                 code="invalid_format",
 587 |                 params={"detail": f"Should be object, but is {type(rawdata)}"},
 588 |             )
 589 |         availabilities = rawdata.get("availabilities")
 590 |         if not isinstance(availabilities, list):
 591 |             raise ValidationError(
 592 |                 self.error_messages["invalid_format"],
 593 |                 code="invalid_format",
 594 |                 params={
 595 |                     "detail": f"`availabilities` should be a list, but is {type(availabilities)}"
 596 |                 },
 597 |             )
 598 |         return availabilities
