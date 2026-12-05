 975 |     def _build_field_data(self, key, fields_config, step, form, auto_required):
 976 |         auto_hidden_reason = self.auto_hidden.get(key)
 977 |         is_auto_required = key in auto_required
 978 | 
 979 |         cfp = self.request.event.cfp
 980 |         field_settings = cfp.fields.get(key, default_fields().get(key, {}))
 981 |         visibility = field_settings.get("visibility", "do_not_ask")
 982 | 
 983 |         if is_auto_required:
 984 |             visibility = "required"
 985 |         elif visibility == "do_not_ask" and not auto_hidden_reason:
 986 |             return None
 987 | 
 988 |         custom_config = next((f for f in fields_config if f.get("key") == key), {})
 989 |         custom_label = custom_config.get("label") or ""
 990 |         custom_help_text = custom_config.get("help_text") or ""
 991 | 
 992 |         if isinstance(custom_label, dict):
 993 |             custom_label = LazyI18nString(custom_label)
 994 |         if isinstance(custom_help_text, dict):
 995 |             custom_help_text = LazyI18nString(custom_help_text)
 996 | 
 997 |         label = (
 998 |             custom_label
 999 |             if has_i18n_content(custom_label)
1000 |             else get_field_label(key, step.label_model)
1001 |         )
1002 | 
1003 |         form_field = None
1004 |         if form and key in form.fields:
1005 |             form_field = form[key]
1006 |             if has_i18n_content(custom_label):
1007 |                 form_field.label = custom_label
1008 |             if has_i18n_content(custom_help_text):
1009 |                 form_field.help_text = rich_text(str(custom_help_text))
1010 | 
1011 |         return {
1012 |             "key": key,
1013 |             "label": label,
1014 |             "help_text": custom_help_text,
1015 |             "required": None
1016 |             if visibility == "do_not_ask"
1017 |             else visibility == "required",
1018 |             "min_length": field_settings.get("min_length"),
1019 |             "max_length": field_settings.get("max_length"),
1020 |             "max": field_settings.get("max"),
1021 |             "is_question": False,
1022 |             "form_field": form_field,
1023 |             "default_value": getattr(form, "default_values", {}).get(key),
1024 |             "auto_hidden_reason": auto_hidden_reason,
1025 |             "is_auto_required": is_auto_required,
1026 |         }
