 217 |     @staticmethod
 218 |     def validate_tag_count(value, min_number, max_number):
 219 |         count = len(value) if value else 0
 220 |         if (min_number and min_number > count) or (max_number and max_number < count):
 221 |             error_message = RequestRequire.get_tag_help_text("", min_number, max_number)
 222 |             error_message += " " + str(_("You selected {count} tags.")).format(
 223 |                 count=count
 224 |             )
 225 |             raise forms.ValidationError(error_message)
