  28 | def add_attribute(attrs, attr, css_class):
  29 |     attrs = attrs or {}
  30 |     class_str = (attrs.get(attr, "") or "").strip()
  31 |     class_str += " " + css_class
  32 |     attrs[attr] = class_str.strip()
  33 |     return attrs
