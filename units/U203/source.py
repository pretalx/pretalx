 183 |     @staticmethod
 184 |     def validate_field_length(value, min_length, max_length, count_in):
 185 |         length = count_length(value, count_in)
 186 |         if (min_length and min_length > length) or (max_length and max_length < length):
 187 |             error_message = RequestRequire.get_help_text(
 188 |                 "", min_length, max_length, count_in
 189 |             )
 190 |             errors = {
 191 |                 "chars": _("You wrote {count} characters."),
 192 |                 "words": _("You wrote {count} words."),
 193 |             }
 194 |             error_message += " " + str(errors[count_in]).format(count=length)
 195 |             raise forms.ValidationError(error_message)
