 358 |     def save(self, *args, **kwargs):
 359 |         if getattr(self, self.code_property, None):
 360 |             return super().save(*args, **kwargs)
 361 | 
 362 |         # Auto-generate code with retry loop to handle unlikely race conditions
 363 |         if "update_fields" in kwargs:
 364 |             kwargs["update_fields"] = {self.code_property}.union(
 365 |                 kwargs["update_fields"]
 366 |             )
 367 |         for attempt in range(
 368 |             3
 369 |         ):  # pragma: no branch -- loop always exits via return or raise
 370 |             self.assign_code()
 371 |             try:
 372 |                 with transaction.atomic():
 373 |                     return super().save(*args, **kwargs)
 374 |             except IntegrityError:
 375 |                 if attempt == 2:
 376 |                     raise
 377 |                 setattr(self, self.code_property, None)
