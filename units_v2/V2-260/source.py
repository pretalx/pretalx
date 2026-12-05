 255 |     def get_widget(self):
 256 |         attrs = {"title": str(self.label or ""), "data-deferred": "true"}
 257 |         if self.with_counts:
 258 |             widget = SelectMultipleWithCount(attrs=attrs, color_field=self._colors())
 259 |             widget.choices = [
 260 |                 (choice.value, CountableOption(choice.label, choice.count or 0))
 261 |                 for choice in self.choices
 262 |             ]
 263 |         else:
 264 |             widget = EnhancedSelectMultiple(attrs=attrs, color_field=self._colors())
 265 |             widget.choices = [(choice.value, choice.label) for choice in self.choices]
 266 |         return widget
