 139 |     def get_extra_flex_field(self, extra_field):
 140 |         if extra_field not in self.extra_flex_field_config["expand"][0]:
 141 |             return None
 142 |         # Serializers are built once and then reused to reduce Python cost at least a little
 143 |         if extra_field not in self._extra_flex_field_serializers:
 144 |             klass, settings = self.Meta.extra_expandable_fields[extra_field]
 145 |             settings = dict(settings)  # copy before mutating shared class attr
 146 |             serializer_class = self._get_serializer_class_from_lazy_string(klass)
 147 |             settings["context"] = self.context
 148 |             settings["parent"] = self
 149 |             for key, value in self.extra_flex_field_config.items():
 150 |                 if value[1] and extra_field in value[1]:
 151 |                     settings[key] = value[1][extra_field]
 152 |             self._extra_flex_field_serializers[extra_field] = serializer_class(
 153 |                 **settings
 154 |             )
 155 |         return self._extra_flex_field_serializers[extra_field]
