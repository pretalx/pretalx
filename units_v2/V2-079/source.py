 112 | def validate_key(*, key, style):
 113 |     if key in acceptable_css_properties:
 114 |         return
 115 |     if key.split("-")[0] in ("background", "border", "margin", "padding"):
 116 |         for value in style[key].split(" "):
 117 |             if value not in acceptable_css_keywords and not valid_css_values.match(
 118 |                 value
 119 |             ):
 120 |                 raise ValidationError(
 121 |                     _("“{value}” is not allowed as attribute of “{key}”").format(
 122 |                         key=key, value=value
 123 |                     )
 124 |                 )
 125 |     else:
 126 |         raise ValidationError(
 127 |             _("You are not allowed to include “{key}” keys in your CSS.").format(
 128 |                 key=key
 129 |             )
 130 |         )
