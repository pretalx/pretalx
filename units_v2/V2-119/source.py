 130 |     def create_option(
 131 |         self, name, value, label, selected, index, subindex=None, attrs=None
 132 |     ):
 133 |         option = super().create_option(
 134 |             name, value, label, selected, index, subindex, attrs
 135 |         )
 136 |         if value and value in self.fonts:
 137 |             option["attrs"]["data-font-family"] = value
 138 |             sample = self.fonts[value].get("sample", "")
 139 |             if sample:
 140 |                 option["attrs"]["data-font-sample"] = sample
 141 |         elif not value and self.default_font:
 142 |             option["attrs"]["data-font-family"] = self.default_font
 143 |         return option
