  23 | @transaction.atomic
  24 | def redeem_access_code(access_code):
  25 |     # Lock so that concurrent redemptions don't exceed ``maximum_uses``
  26 |     locked = (
  27 |         SubmitterAccessCode.objects.select_for_update()
  28 |         .filter(pk=access_code.pk)
  29 |         .first()
  30 |     )
  31 |     if locked is None or not locked.redemptions_valid:
  32 |         raise SubmissionError(_("This access code can no longer be used."))
  33 |     SubmitterAccessCode.objects.filter(pk=access_code.pk).update(
  34 |         redeemed=F("redeemed") + 1
  35 |     )
  36 |     access_code.refresh_from_db(fields=["redeemed"])
