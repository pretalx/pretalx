 187 | def get_thumbnail_field_name(image, size):
 188 |     thumbnail_field_name = f"{image.field.name}_thumbnail"
 189 |     if size != "default":
 190 |         thumbnail_field_name += f"_{size}"
 191 |     return thumbnail_field_name
