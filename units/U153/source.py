 174 |     def render(self, record, table, value, bound_column, **kwargs):
 175 |         # We can’t call super() here, because there is no way to inject
 176 |         # extra context into TemplateColumn.
 177 |         # So instead we’re adding our own extra context here and then
 178 |         # proceed with the vendored TemplateColumn.render() method
 179 |         context = getattr(table, "context", None) or {}
 180 |         context["table"] = table
 181 |         if not isinstance(context, Context):
 182 |             context = Context(context)
 183 |         for key, context_value in self.template_context.items():
 184 |             if callable(context_value):
 185 |                 context[key] = context_value(record, table)
 186 |             else:
 187 |                 context[key] = context_value
 188 |         context[self.context_object_name] = record
 189 | 
 190 |         additional_context = {
 191 |             "default": bound_column.default,
 192 |             "column": bound_column,
 193 |             "record": record,
 194 |             "value": value,
 195 |             "row_counter": kwargs["bound_row"].row_counter,
 196 |         }
 197 |         additional_context.update(self.extra_context)
 198 |         with context.update(additional_context):
 199 |             # Cells always escape, whatever the surrounding page does.
 200 |             outer_autoescape = context.autoescape
 201 |             context.autoescape = True
 202 |             try:
 203 |                 if self.template_code:
 204 |                     result = Template(self.template_code).render(context)
 205 |                 else:
 206 |                     # Render into the context we already have instead of
 207 |                     # passing request=, which builds a fresh RequestContext
 208 |                     # and runs every context processor once per cell.
 209 |                     result = _cached_template(self.template_name).template.render(
 210 |                         context
 211 |                     )
 212 |             finally:
 213 |                 context.autoescape = outer_autoescape
 214 |             if not result.strip():
 215 |                 return self.placeholder
 216 |             return result
