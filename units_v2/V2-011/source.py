 527 |     def value(self, record, table, **kwargs):
 528 |         answer = table.get_answer_for_question(record, self.question.id)
 529 |         if not answer:
 530 |             return None
 531 |         variant = answer.question.variant
 532 |         if variant == "multiple_choice":
 533 |             return [str(option.answer) for option in answer.options.all()]
 534 |         if variant == "boolean":
 535 |             return answer.boolean_answer
 536 |         if variant == "file":
 537 |             if not answer.answer_file:
 538 |                 return None
 539 |             return get_base_url(table.event) + answer.answer_file.url
 540 |         if variant in ("date", "datetime"):
 541 |             try:
 542 |                 value = dt.datetime.fromisoformat(str(answer.answer))
 543 |             except ValueError:
 544 |                 return answer.answer_string or None
 545 |             if variant == "date":
 546 |                 return value.date()
 547 |             if dj_timezone.is_naive(value):
 548 |                 value = value.replace(tzinfo=table.event.tz)
 549 |             return value
 550 |         if variant == "number":
 551 |             try:
 552 |                 number = Decimal(answer.answer)
 553 |             except InvalidOperation:
 554 |                 number = None
 555 |             if number is not None and number.is_finite() and math.isfinite(number):
 556 |                 return number
 557 |         return answer.answer_string or None
