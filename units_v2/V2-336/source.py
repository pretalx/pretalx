 650 |     def post(self, *args, **kwargs):
 651 |         stored = self.storage.get_step_data("localisation") or {}
 652 |         tz = stored.get(f"{self.get_form_prefix('localisation')}-timezone")
 653 |         if tz:
 654 |             with suppress(KeyError, ValueError):
 655 |                 timezone.activate(tz)
 656 |         return super().post(*args, **kwargs)
