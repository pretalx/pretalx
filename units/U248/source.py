 839 | def get_field_label(field_key, model):
 840 |     if label := cfp_field_labels().get(field_key):
 841 |         return label
 842 |     try:
 843 |         field = model._meta.get_field(field_key)
 844 |     except FieldDoesNotExist:
 845 |         return field_key.replace("_", " ").title()
 846 |     else:
 847 |         return field.verbose_name
