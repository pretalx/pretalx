 128 |     def get_instance_data(self):
 129 |         """Get a dictionary of field values for this instance.
 130 | 
 131 |         Used for change tracking in log_action. Excludes auto-updated
 132 |         fields like timestamps and sensitive data.
 133 |         Does not handle many-to-many fields.
 134 |         """
 135 |         excluded_fields = {
 136 |             "created",
 137 |             "updated",
 138 |             "is_active",
 139 |             "last_login",
 140 |             "user",
 141 |             "event",
 142 |             "code",
 143 |         }
 144 |         data = {}
 145 | 
 146 |         for field in self._meta.fields:
 147 |             if (
 148 |                 field.name in excluded_fields
 149 |                 or field.name in SENSITIVE_KEYS
 150 |                 or "thumbnail" in field.name
 151 |                 or getattr(field, "auto_now", False)
 152 |                 or getattr(field, "auto_now_add", False)
 153 |             ):
 154 |                 continue
 155 | 
 156 |             if isinstance(field, models.ForeignKey):
 157 |                 data[field.name] = getattr(self, field.attname, None)
 158 |                 continue
 159 | 
 160 |             value = getattr(self, field.name, None)
 161 | 
 162 |             match field:
 163 |                 case models.FileField():
 164 |                     data[field.name] = value.name if value else None
 165 |                 case models.UUIDField():
 166 |                     data[field.name] = str(value) if value else None
 167 |                 case _:
 168 |                     data[field.name] = serialize_log_value(value)
 169 |         return data
