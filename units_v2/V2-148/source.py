 106 | def load_img(image):
 107 |     from PIL import Image  # noqa: PLC0415 -- slow import
 108 | 
 109 |     try:
 110 |         img = _open_image(image)
 111 |     except Image.UnidentifiedImageError:
 112 |         return None
 113 | 
 114 |     if (img.mode == "P" and "transparency" in img.info) or img.mode.lower() in (
 115 |         "la",
 116 |         "pa",
 117 |     ):
 118 |         img = img.convert("RGBA")
 119 |     elif img.mode not in ("RGB", "RGBA"):
 120 |         img = img.convert("RGB")
 121 |     return img
