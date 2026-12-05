 277 |     def format_output(self, rendered_widgets, id_):
 278 |         css_classes = "i18n-form-group i18n-markdown-group"
 279 |         if len(rendered_widgets) <= 1:
 280 |             css_classes += " i18n-form-single-language"
 281 |         return f'<div class="{css_classes}" id="{escape(id_)}">{"".join(rendered_widgets)}</div>'
