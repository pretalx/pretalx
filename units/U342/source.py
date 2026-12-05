 112 | def _channel_luminance(c):
 113 |     return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
