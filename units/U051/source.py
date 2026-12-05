  63 | def get_font_css(event):
  64 |     """Generate CSS for event-selected custom fonts.
  65 | 
  66 |     Returns @font-face rules and CSS variable overrides, or empty string
  67 |     if no custom fonts are selected.
  68 |     """
  69 |     heading_font = event.display_settings.get("heading_font", "")
  70 |     text_font = event.display_settings.get("text_font", "")
  71 | 
  72 |     if not heading_font and not text_font:
  73 |         return ""
  74 | 
  75 |     fonts = get_fonts(event)
  76 |     if not fonts:
  77 |         return ""
  78 | 
  79 |     selected = set()
  80 |     if heading_font and heading_font in fonts:
  81 |         selected.add(heading_font)
  82 |     if text_font and text_font in fonts:
  83 |         selected.add(text_font)
  84 | 
  85 |     if not selected:
  86 |         return ""
  87 | 
  88 |     parts = []
  89 |     font_face_css = get_font_definitions(fonts, selected)
  90 |     if font_face_css:
  91 |         parts.append(font_face_css)
  92 | 
  93 |     fallback = "var(--font-fallback)"
  94 |     variables = []
  95 |     if heading_font and heading_font in fonts:
  96 |         variables.append(f'  --font-family-title: "{heading_font}", {fallback};')
  97 |     if text_font and text_font in fonts:
  98 |         variables.append(f'  --font-family: "{text_font}", {fallback};')
  99 |     parts.append(":root {\n" + "\n".join(variables) + "\n}")
 100 | 
 101 |     return "\n".join(parts)
