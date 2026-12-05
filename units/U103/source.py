  23 | def get_font_definitions(fonts, selected_fonts):
  24 |     """Generate @font-face CSS rules for the given font families.
  25 | 
  26 |     Args:
  27 |         fonts: dict from get_fonts() — all available fonts
  28 |         selected_fonts: iterable of font family names to generate rules for
  29 |     Returns:
  30 |         str of @font-face CSS rules
  31 |     """
  32 |     rules = []
  33 |     for font_name in selected_fonts:
  34 |         if font_name not in fonts:
  35 |             continue
  36 |         font = fonts[font_name]
  37 |         for variant, formats in font.items():
  38 |             if not isinstance(formats, dict):
  39 |                 continue
  40 |             srcs = [
  41 |                 f"url('{static(formats[fmt])}') format('{fmt}')"
  42 |                 for fmt in ("woff2", "woff", "truetype")
  43 |                 if fmt in formats
  44 |             ]
  45 |             if not srcs:
  46 |                 continue
  47 |             rules.append("@font-face {")
  48 |             rules.append(f'  font-family: "{font_name}";')
  49 |             if variant in ("italic", "bolditalic"):
  50 |                 rules.append("  font-style: italic;")
  51 |             else:
  52 |                 rules.append("  font-style: normal;")
  53 |             if variant in ("bold", "bolditalic"):
  54 |                 rules.append("  font-weight: bold;")
  55 |             else:
  56 |                 rules.append("  font-weight: normal;")
  57 |             rules.append(f"  src: {', '.join(srcs)};")
  58 |             rules.append("  font-display: swap;")
  59 |             rules.append("}")
  60 |     return "\n".join(rules)
