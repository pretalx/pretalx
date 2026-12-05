 197 |     def get_context(self, name, value, attrs):
 198 |         context = super().get_context(name, value, attrs)
 199 |         context["widget"]["has_error"] = "aria-invalid" in context["widget"]["attrs"]
 200 |         widget_id = context["widget"]["attrs"].get("id")
 201 |         if widget_id:
 202 |             for subwidget, suffix in zip(
 203 |                 context["widget"]["subwidgets"], self.widgets_names, strict=True
 204 |             ):
 205 |                 subwidget["attrs"]["id"] = f"{widget_id}{suffix}"
 206 |         return context
