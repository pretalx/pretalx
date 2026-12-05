 166 |     def __init__(self, *args, template_context=None, placeholder=None, **kwargs):
 167 |         if name := kwargs.pop("context_object_name", None):
 168 |             self.context_object_name = name
 169 |         if placeholder is not None:
 170 |             self.placeholder = placeholder
 171 |         self.template_context = template_context or {}
 172 |         super().__init__(*args, **kwargs)
