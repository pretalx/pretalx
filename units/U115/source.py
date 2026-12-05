 311 |     def create_option(
 312 |         self, name, value, label, selected, index, subindex=None, attrs=None
 313 |     ):
 314 |         option = super().create_option(
 315 |             name, value, label, selected, index, subindex, attrs
 316 |         )
 317 |         if value and getattr(value, "instance", None):
 318 |             if self.description_field and (
 319 |                 description := getattr(value.instance, self.description_field, None)
 320 |             ):
 321 |                 option["attrs"]["data-description"] = description
 322 |             if self.color_field and (
 323 |                 color := getattr(value.instance, self.color_field, None)
 324 |             ):
 325 |                 option["attrs"]["data-color"] = color
 326 |         elif self.color_field and callable(self.color_field):
 327 |             option["attrs"]["data-color"] = self.color_field(value)
 328 |         return option
