 124 | def _validate_safe_extra_context(safe_extra_context):
 125 |     if not safe_extra_context:
 126 |         return
 127 |     for key, value in safe_extra_context.items():
 128 |         if not isinstance(
 129 |             value, (SafeString, EmailAlternativeString, UrlString, int, float, Decimal)
 130 |         ):
 131 |             raise TypeError(
 132 |                 f"safe_extra_context[{key!r}] must be a SafeString "
 133 |                 f"(e.g. via django.utils.safestring.mark_safe), a "
 134 |                 f"EmailAlternativeString, a urlman UrlString "
 135 |                 f"(e.g. obj.urls.foo), or a numeric type, got "
 136 |                 f"{type(value).__name__!r}. Wrap internally-built "
 137 |                 "values in mark_safe, or register a placeholder for "
 138 |                 "user-controlled values."
 139 |             )
