  91 | def parse_attributes(parser, token, props, slots=()):
  92 |     bits = token.split_contents()
  93 |     tag_name = bits[0]
  94 |     attributes = {}
  95 |     for bit in bits[1:]:
  96 |         name, separator, value = bit.partition("=")
  97 |         if not separator or not value:
  98 |             raise TemplateSyntaxError(
  99 |                 f"{{% {tag_name} %}} takes attribute=value pairs, but got {bit!r}."
 100 |             )
 101 |         if name not in props:
 102 |             accepted = ", ".join(sorted(props)) or "none"
 103 |             known_slots = f" Slots: {', '.join(sorted(slots))}." if slots else ""
 104 |             raise TemplateSyntaxError(
 105 |                 f"{{% {tag_name} %}} got an unknown attribute {name!r}. "
 106 |                 f"Accepted attributes: {accepted}.{known_slots}"
 107 |             )
 108 |         if name in attributes:
 109 |             raise TemplateSyntaxError(
 110 |                 f"{{% {tag_name} %}} got the attribute {name!r} twice."
 111 |             )
 112 |         attributes[name] = parser.compile_filter(value)
 113 |     return attributes
