 961 |     def _get_ordered_field_keys(self, fields_config, step_fields, always_required=None):
 962 |         always_required = always_required or set()
 963 |         if fields_config:
 964 |             ordered_keys = [f.get("key") for f in fields_config if f.get("key")]
 965 |             for key in step_fields:
 966 |                 if key not in ordered_keys:
 967 |                     if key in always_required:
 968 |                         ordered_keys.insert(0, key)
 969 |                     else:
 970 |                         ordered_keys.append(key)
 971 |         else:
 972 |             ordered_keys = list(step_fields)
 973 |         return ordered_keys
