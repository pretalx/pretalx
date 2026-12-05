  42 | def validate_image(f):
  43 |     if f is None:
  44 |         return
  45 | 
  46 |     if hasattr(f, "temporary_file_path"):
  47 |         file = f.temporary_file_path()
  48 |     elif hasattr(f, "read"):
  49 |         if hasattr(f, "seek") and callable(f.seek):
  50 |             f.seek(0)
  51 |         file = BytesIO(f.read())
  52 |     else:
  53 |         file = BytesIO(f["content"])
  54 | 
  55 |     from PIL import Image  # noqa: PLC0415 -- slow import
  56 | 
  57 |     try:
  58 |         image = _open_image(file)
  59 |         image.verify()
  60 |     except (Image.DecompressionBombError, Image.DecompressionBombWarning):
  61 |         raise ValidationError(
  62 |             _(
  63 |                 "The file you uploaded has a very large number of pixels, please upload a picture with smaller dimensions."
  64 |             )
  65 |         ) from None
  66 |     except Exception as exc:
  67 |         raise ValidationError(
  68 |             _(
  69 |                 "Upload a valid image. The file you uploaded was either not an image or a corrupted image."
  70 |             )
  71 |         ) from exc
  72 |     if hasattr(f, "seek") and callable(f.seek):
  73 |         f.seek(0)
