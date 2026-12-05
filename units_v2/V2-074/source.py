 152 | def settings_snapshot(obj, *forms):
 153 |     data = obj.get_instance_data()
 154 |     columns = {}
 155 |     for key in settings_keys(*forms):
 156 |         path, name = key.split(".", 1)
 157 |         if path in data:
 158 |             columns.setdefault(path, set()).add(name)
 159 |             values = data[path] or {}
 160 |             if name in values:
 161 |                 data[key] = values[name]
 162 |             else:
 163 |                 data[key] = obj._meta.get_field(path).default().get(name)
 164 |         else:
 165 |             data[key] = serialize_setting_value(
 166 |                 getattr(getattr(obj, path), name), obj.locales
 167 |             )
 168 |     for column, broken_out in columns.items():
 169 |         data[column] = {
 170 |             key: value
 171 |             for key, value in (data[column] or {}).items()
 172 |             if key not in broken_out
 173 |         }
 174 |     return data
