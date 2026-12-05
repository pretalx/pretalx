 177 | @contextmanager
 178 | def log_settings_changes(obj, action, *, person, forms=(), force=False):
 179 |     old_obj = obj.__class__.objects.get(pk=obj.pk)
 180 |     old_data = settings_snapshot(old_obj, *forms)
 181 |     yield
 182 |     new_data = settings_snapshot(obj, *forms)
 183 |     if old_data.get("custom_css") != new_data.get("custom_css"):
 184 |         old_data["custom_css"] = custom_css_text(old_obj.custom_css)
 185 |         new_data["custom_css"] = custom_css_text(obj.custom_css)
 186 |     log = obj.log_action(
 187 |         action, person=person, orga=True, old_data=old_data, new_data=new_data
 188 |     )
 189 |     if force and not log:
 190 |         obj.log_action(action, person=person, orga=True)
