 103 |     def __init__(self, *args, **kwargs):
 104 |         super().__init__(*args, **kwargs)
 105 |         count_in = self.event.cfp.settings["count_length_in"]
 106 |         for key in self.Meta.request_require:
 107 |             visibility = self.event.cfp.fields.get(key, default_fields()[key])[
 108 |                 "visibility"
 109 |             ]
 110 |             if visibility == "do_not_ask":
 111 |                 self.fields.pop(key, None)
 112 |             elif field := self.fields.get(key):
 113 |                 field.required = visibility == "required"
 114 |                 field.widget.is_required = field.required
 115 |                 min_value = self.event.cfp.fields.get(key, {}).get("min_length")
 116 |                 max_value = self.event.cfp.fields.get(key, {}).get("max_length")
 117 |                 if min_value or max_value:
 118 |                     if min_value:
 119 |                         field.widget.attrs["data-minlength"] = min_value
 120 |                     if max_value:
 121 |                         field.widget.attrs["data-maxlength"] = max_value
 122 |                     field.widget.attrs["data-count-in"] = count_in
 123 |                     field.validators.append(
 124 |                         partial(
 125 |                             self.validate_field_length,
 126 |                             min_length=min_value,
 127 |                             max_length=max_value,
 128 |                             count_in=count_in,
 129 |                         )
 130 |                     )
 131 |                     field.original_help_text = getattr(field, "original_help_text", "")
 132 |                     field.added_help_text = self.get_help_text(
 133 |                         "", min_value, max_value, count_in
 134 |                     )
 135 |                     field.help_text = (
 136 |                         field.original_help_text + " " + field.added_help_text
 137 |                     )
 138 |         if field := self.fields.get("tags"):
 139 |             min_number, max_number = self.event.cfp.tag_limits
 140 |             field.original_help_text = getattr(
 141 |                 field, "original_help_text", field.help_text or ""
 142 |             )
 143 |             if min_number or max_number:
 144 |                 field.validators.append(
 145 |                     partial(
 146 |                         self.validate_tag_count,
 147 |                         min_number=min_number,
 148 |                         max_number=max_number,
 149 |                     )
 150 |                 )
 151 |                 field.added_help_text = self.get_tag_help_text(
 152 |                     "", min_number, max_number
 153 |                 )
 154 |                 field.help_text = (
 155 |                     field.original_help_text + " " + field.added_help_text
 156 |                 ).strip()
 157 |             elif field.original_help_text:
 158 |                 field.help_text = field.original_help_text
