  54 |     def render_placeholder(self, placeholder):
  55 |         identifier = placeholder.identifier
  56 |         if identifier in self.cache:
  57 |             return self.cache[identifier]
  58 |         try:
  59 |             value = placeholder.render(self.context_args)
  60 |         except (FieldFetchBlocked, DatabaseError):
  61 |             raise
  62 |         except Exception as e:
  63 |             raise MailPlaceholderError(
  64 |                 f"Placeholder {identifier!r} raised {type(e).__name__}: {e!s}"
  65 |             ) from e
  66 |         self.cache[identifier] = value
  67 |         return value
