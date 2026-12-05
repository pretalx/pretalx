 165 | def _resolve_fonts(event=None):
 166 |     """Determine the reportlab font names to use for this event.
 167 | 
 168 |     Returns (heading_font_name, text_font_name, text_italic_font_name)
 169 |     for use with reportlab ParagraphStyle fontName. Falls back to
 170 |     built-in defaults when no event is given or no custom fonts are set.
 171 |     """
 172 |     heading_font_name = "Titillium-Bold"
 173 |     text_font_name = "Muli"
 174 |     text_italic_font_name = "Muli-Italic"
 175 | 
 176 |     if not event:
 177 |         return heading_font_name, text_font_name, text_italic_font_name
 178 | 
 179 |     fonts = get_fonts(event)
 180 |     heading_font_setting = event.display_settings.get("heading_font", "")
 181 |     text_font_setting = event.display_settings.get("text_font", "")
 182 | 
 183 |     if heading_font_setting and heading_font_setting in fonts:
 184 |         registered = _register_plugin_font(
 185 |             heading_font_setting, fonts[heading_font_setting]
 186 |         )
 187 |         if "regular" in registered:
 188 |             heading_font_name = heading_font_setting
 189 |             if "bold" in registered:
 190 |                 heading_font_name = heading_font_setting + "-Bold"
 191 | 
 192 |     if text_font_setting and text_font_setting in fonts:
 193 |         registered = _register_plugin_font(text_font_setting, fonts[text_font_setting])
 194 |         if "regular" in registered:
 195 |             text_font_name = text_font_setting
 196 |             if "italic" in registered:
 197 |                 text_italic_font_name = text_font_setting + "-Italic"
 198 |             else:
 199 |                 text_italic_font_name = text_font_setting
 200 | 
 201 |     return heading_font_name, text_font_name, text_italic_font_name
