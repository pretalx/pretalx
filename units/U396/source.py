 207 |     @property
 208 |     def tag_limits(self) -> tuple[int | None, int | None]:
 209 |         field = self.fields.get("tags") or default_fields()["tags"]
 210 |         return field.get("min"), field.get("max")
