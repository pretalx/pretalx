 532 |     @property
 533 |     def answer_string(self):
 534 |         if self.question.variant in ("number", "string", "text", "url"):
 535 |             return self.answer or ""
 536 |         if self.question.variant == "boolean":
 537 |             if self.boolean_answer is True:
 538 |                 return _("Yes")
 539 |             if self.boolean_answer is False:
 540 |                 return _("No")
 541 |             return ""
 542 |         if self.question.variant in ("date", "datetime"):
 543 |             try:
 544 |                 value = dt.datetime.fromisoformat(str(self.answer))
 545 |                 if self.question.variant == "date":
 546 |                     return date_format(value.date(), "SHORT_DATE_FORMAT")
 547 |                 if is_naive(value):
 548 |                     value = value.replace(tzinfo=self.event.tz)
 549 |                 return date_format(
 550 |                     value.astimezone(self.event.tz), "SHORT_DATETIME_FORMAT"
 551 |                 )
 552 |             except (ValueError, OverflowError):
 553 |                 return self.answer
 554 |         if self.question.variant == "file":
 555 |             return self.answer_file.url if self.answer_file else ""
 556 |         return ", ".join(str(option.answer) for option in self.options.all())
