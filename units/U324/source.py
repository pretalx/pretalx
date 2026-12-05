 181 |     def validate(self, value):
 182 |         super().validate(value)
 183 |         # We only need to validate newly uploaded images.
 184 |         if isinstance(value, UploadedFile):
 185 |             validate_image(value)
