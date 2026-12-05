 246 | @register()
 247 | def check_pillow_webp(app_configs, **kwargs):
 248 |     if app_configs:
 249 |         return []
 250 |     from PIL import features  # noqa: PLC0415 -- slow import
 251 | 
 252 |     if not features.check("webp"):
 253 |         return [
 254 |             CheckMessage(
 255 |                 level=WARNING,
 256 |                 msg="Pillow is installed without WebP support; image uploads will not be processed and thumbnails will not be generated.",
 257 |                 hint=(
 258 |                     "pretalx will keep working and serve uploaded images at their original resolution, "
 259 |                     "but you should install libwebp on the host and reinstall Pillow from source in the venv "
 260 |                     "(e.g. `pip install --force-reinstall --no-cache-dir --no-binary :all: Pillow`). "
 261 |                     "Verify with `python -c 'from PIL import features; features.pilinfo()'`."
 262 |                 ),
 263 |                 id="pretalx.W005",
 264 |             )
 265 |         ]
 266 |     return []
