  33 | @app.task(name="pretalx.generate_thumbnails")
  34 | def task_generate_thumbnails(*, model: str, pk: int, field: str):
  35 |     from pretalx.common.image import (  # noqa: PLC0415 -- leaf
  36 |         THUMBNAIL_SIZES,
  37 |         create_thumbnail,
  38 |         get_image_for_model,
  39 |     )
  40 | 
  41 |     image = get_image_for_model(model=model, pk=pk, field=field)
  42 |     if not image:
  43 |         return
  44 |     for size in THUMBNAIL_SIZES:
  45 |         try:
  46 |             with scopes_disabled():
  47 |                 create_thumbnail(image, size)
  48 |         except (OSError, SyntaxError, ValueError):
  49 |             logger.exception(
  50 |                 "Could not regenerate %s thumbnail for %s", size, image.path
  51 |             )
