  76 | def _save_image_as_webp(img, field, filename, *, source):
  77 |     """Save a PIL image as WebP to a model field safely."""
  78 |     buffer = BytesIO()
  79 |     img.save(
  80 |         buffer,
  81 |         format="WEBP",
  82 |         quality=95,  # Not too much compression in case images are used in print
  83 |         method=6,  # Max effort / smallest image, as we run async
  84 |         lossless=False,
  85 |     )
  86 |     source_name = source.name
  87 |     field.save(filename, ContentFile(buffer.getvalue()), save=False)
  88 |     instance = field.instance
  89 |     # If a new file was uploaded while we processed the old one, we do not
  90 |     # want to everride it.
  91 |     with transaction.atomic():
  92 |         current_name = (
  93 |             type(instance)
  94 |             ._base_manager.select_for_update()
  95 |             .filter(pk=instance.pk)
  96 |             .values_list(source.field.name, flat=True)
  97 |             .first()
  98 |         )
  99 |         if current_name == source_name:
 100 |             instance.save(update_fields=[field.field.name])
 101 |             return True
 102 |     field.storage.delete(field.name)
 103 |     return False
