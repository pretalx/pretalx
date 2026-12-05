 103 |     def clean_count_length_in(self):
 104 |         count_length_in = self.cleaned_data["count_length_in"]
 105 |         if count_length_in != "chars":
 106 |             return count_length_in
 107 |         # If we switch to counting lengths in characters, we need to make sure
 108 |         # that none of our limits are configured to be larger than the db fields.
 109 |         for field_key, config in self.instance.fields.items():
 110 |             if field_key not in CONFIGURABLE_LENGTH_FIELDS:
 111 |                 continue
 112 |             model_field = get_length_field(field_key)
 113 |             if not model_field.max_length:
 114 |                 continue
 115 |             length = max(config.get("min_length") or 0, config.get("max_length") or 0)
 116 |             if length > model_field.max_length:
 117 |                 raise forms.ValidationError(
 118 |                     _(
 119 |                         "The “{field}” field is configured with a length of "
 120 |                         "{length}, but it can only hold {max_length} characters. "
 121 |                         "Please change its length before counting in characters."
 122 |                     ).format(
 123 |                         field=model_field.verbose_name,
 124 |                         length=length,
 125 |                         max_length=model_field.max_length,
 126 |                     )
 127 |                 )
 128 |         return count_length_in
