 377 |     def to_python(self, value):
 378 |         result = super().to_python(value)
 379 |         if result is not None:
 380 |             try:
 381 |                 result.astimezone(dt.UTC)
 382 |             except OverflowError:
 383 |                 raise ValidationError(
 384 |                     self.error_messages["invalid"], code="invalid"
 385 |                 ) from None
 386 |         return result
