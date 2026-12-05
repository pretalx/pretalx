 519 |     def save(self, *args, update_fields=None, **kwargs):
 520 |         if update_fields is not None and "answer_file" in update_fields:
 521 |             self.answer = "file://" + self.answer_file.name
 522 |             update_fields = {*update_fields, "answer"}
 523 |         return super().save(*args, update_fields=update_fields, **kwargs)
