  44 |     def __get__(self, instance, cls=None):
  45 |         if instance is not None and self._model_is_gone(instance):
  46 |             self.field.set_cached_value(instance, None)
  47 |             return None
  48 |         if instance is not None and instance._state.fetch_mode is models.FETCH_RAISE:
  49 |             instance._state.fetch_mode = models.FETCH_ONE
  50 |             try:
  51 |                 return super().__get__(instance, cls)
  52 |             finally:
  53 |                 instance._state.fetch_mode = models.FETCH_RAISE
  54 |         return super().__get__(instance, cls)
