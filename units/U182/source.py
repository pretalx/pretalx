 160 |     @staticmethod
 161 |     def get_help_text(text, min_length, max_length, count_in="chars"):
 162 |         if not min_length and not max_length:
 163 |             return text
 164 |         text = str(text) + " " if text else ""
 165 |         texts = {
 166 |             "minmaxwords": _(
 167 |                 "Please write between {min_length} and {max_length} words."
 168 |             ),
 169 |             "minmaxchars": _(
 170 |                 "Please write between {min_length} and {max_length} characters."
 171 |             ),
 172 |             "minwords": _("Please write at least {min_length} words."),
 173 |             "minchars": _("Please write at least {min_length} characters."),
 174 |             "maxwords": _("Please write at most {max_length} words."),
 175 |             "maxchars": _("Please write at most {max_length} characters."),
 176 |         }
 177 |         length = ("min" if min_length else "") + ("max" if max_length else "")
 178 |         message = texts[length + count_in].format(
 179 |             min_length=min_length, max_length=max_length
 180 |         )
 181 |         return (text + str(message)).strip()
