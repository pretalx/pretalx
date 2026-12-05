 291 |     def clean(self, value, initial=None):
 292 |         if not isinstance(value, dict):
 293 |             return None
 294 | 
 295 |         action = value.get("action", "keep")
 296 |         file = value.get("file")
 297 | 
 298 |         if action == "keep":
 299 |             if self.required and not self.current_picture:
 300 |                 raise ValidationError(
 301 |                     _("Please provide a profile picture!"), code="required"
 302 |                 )
 303 |             return None
 304 | 
 305 |         if action == "remove":
 306 |             if self.required:
 307 |                 raise ValidationError(
 308 |                     _("Please provide a profile picture!"), code="required"
 309 |                 )
 310 |             return False
 311 | 
 312 |         if action.startswith("select_"):
 313 |             if self.upload_only:
 314 |                 raise ValidationError(_("Invalid picture selection."), code="invalid")
 315 |             pk_str = action[len("select_") :]
 316 |             try:
 317 |                 pk = int(pk_str)
 318 |             except (ValueError, TypeError):
 319 |                 raise ValidationError(
 320 |                     _("Invalid picture selection."), code="invalid"
 321 |                 ) from None
 322 |             try:
 323 |                 return ProfilePicture.objects.get(pk=pk, user=self.user)
 324 |             except ProfilePicture.DoesNotExist:
 325 |                 raise ValidationError(
 326 |                     _("Invalid picture selection."), code="invalid"
 327 |                 ) from None
 328 | 
 329 |         if action == "upload":
 330 |             if not file:
 331 |                 raise ValidationError(_("No file was uploaded."), code="required")
 332 |             extension = Path(file.name).suffix.lower()
 333 |             valid_type = (
 334 |                 extension in IMAGE_EXTENSIONS
 335 |                 and file.content_type in self.ALLOWED_TYPES
 336 |             )
 337 |             if not valid_type:
 338 |                 raise ValidationError(
 339 |                     _("Please upload an image file (JPG, PNG, GIF, or WebP)."),
 340 |                     code="invalid",
 341 |                 )
 342 |             if file.size > self.MAX_SIZE:
 343 |                 raise ValidationError(
 344 |                     _("Please do not upload files larger than {size}!").format(
 345 |                         size="10 MB"
 346 |                     ),
 347 |                     code="invalid",
 348 |                 )
 349 |             validate_image(file)
 350 |             return file
