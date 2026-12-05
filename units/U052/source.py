 124 | def process_image(*, image, generate_thumbnail=False):
 125 |     """
 126 |     This function receives an image that has been uploaded, and processes it
 127 |     by reducing its file size and stripping its metadata.
 128 |     All images are converted to WebP.
 129 |     """
 130 |     try:
 131 |         img = load_img(image)
 132 |     except Exception:  # noqa: BLE001 -- worker must not crash
 133 |         # We keep the file rather than deleting user data, but we only ever
 134 |         # serve it as image data type to be safe against e.g. XSS.
 135 |         logger.exception("Failed to process image %s, leaving it in place", image.name)
 136 |         return
 137 |     if not img:
 138 |         if not isinstance(image.field, models.ImageField):
 139 |             return
 140 |         # An image was loaded successfully but is empty / not in an allowed
 141 |         # format, so we delete it.
 142 |         instance = image.instance
 143 |         fields = [image]
 144 |         update_fields = [image.field.name]
 145 |         for size in THUMBNAIL_SIZES:
 146 |             thumbnail_field_name = get_thumbnail_field_name(image, size)
 147 |             try:
 148 |                 instance._meta.get_field(thumbnail_field_name)
 149 |             except FieldDoesNotExist:
 150 |                 continue
 151 |             thumbnail = getattr(instance, thumbnail_field_name)
 152 |             if thumbnail:
 153 |                 fields.append(thumbnail)
 154 |                 update_fields.append(thumbnail_field_name)
 155 |         try:
 156 |             for field in fields:
 157 |                 field.delete(save=False)
 158 |             instance.save(update_fields=update_fields)
 159 |         except Exception:
 160 |             logger.exception("Failed to delete undecodable image %s", image.name)
 161 |         return
 162 |     from PIL import ExifTags, Image, ImageOps  # noqa: PLC0415 -- slow import
 163 | 
 164 |     # We downscale FIRST and then operate on the smaller image to prevent memory issues
 165 |     max_size = (settings.IMAGE_DEFAULT_MAX_WIDTH, settings.IMAGE_DEFAULT_MAX_HEIGHT)
 166 |     if img.getexif().get(ExifTags.Base.Orientation) in (5, 6, 7, 8):
 167 |         max_size = max_size[::-1]
 168 |     img.thumbnail(max_size, resample=Image.Resampling.LANCZOS)
 169 |     ImageOps.exif_transpose(img, in_place=True)
 170 | 
 171 |     # Overwrite the original image with the processed, converted image
 172 |     path = Path(image.path)
 173 |     save_path = path.with_suffix(".webp")
 174 | 
 175 |     image_field = getattr(image.instance, image.field.name)
 176 |     if not _save_image_as_webp(img, image_field, save_path.name, source=image):
 177 |         return
 178 |     if save_path != path:
 179 |         with suppress(Exception):
 180 |             path.unlink()
 181 | 
 182 |     if generate_thumbnail:
 183 |         for size in THUMBNAIL_SIZES:
 184 |             create_thumbnail(image, size, processed_img=img)
