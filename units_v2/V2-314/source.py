 197 |     def value_template_role(self, record):
 198 |         if record.template and record.template.role:
 199 |             return record.template.role
 200 |         return None
