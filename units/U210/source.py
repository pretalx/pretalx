  17 | @app.task(name="pretalx.process_image")
  18 | def task_process_image(
  19 |     *, model: str, pk: int, field: str, generate_thumbnail: bool, name=None
  20 | ):
  21 |     from pretalx.common.image import get_image_for_model, process_image  # noqa: PLC0415 -- leaf
  22 | 
  23 |     image = get_image_for_model(model=model, pk=pk, field=field)
  24 |     if not image or (name is not None and image.name != name):
  25 |         return
  26 |     try:
  27 |         with scopes_disabled():
  28 |             process_image(image=image, generate_thumbnail=generate_thumbnail)
  29 |     except (OSError, SyntaxError, ValueError):
  30 |         logger.exception("Could not process image %s", image.path)
