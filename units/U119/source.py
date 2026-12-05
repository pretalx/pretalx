  27 | @register.inclusion_tag("common/forms/errors.html")
  28 | def form_errors(*forms, fields=True):
  29 |     """Render one error summary covering all given forms.
  30 | 
  31 |     Makes sure form errors do not double-render.
  32 |     """
  33 |     forms = [
  34 |         form
  35 |         for form in _flatten(forms)
  36 |         if not getattr(form, "error_summary_rendered", False)
  37 |     ]
  38 |     errors = []
  39 |     for form in forms:
  40 |         form.error_summary_rendered = True
  41 |         if hasattr(form, "non_form_errors"):
  42 |             errors += list(form.non_form_errors())
  43 |             continue
  44 |         errors += list(form.non_field_errors())
  45 |         for field in form.hidden_fields():
  46 |             errors += list(field.errors)
  47 |     field_errors = (
  48 |         [field for form in forms for field in fields_with_errors(form)]
  49 |         if fields
  50 |         else []
  51 |     )
  52 |     return {"errors": errors, "field_errors": field_errors}
