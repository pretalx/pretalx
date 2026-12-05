 449 |     def get_context_data(self, **kwargs):
 450 |         ctx = super().get_context_data(**kwargs)
 451 |         for name in ("action_text", "action_title", "action_object_name"):
 452 |             value = getattr(self, name)
 453 |             ctx[name] = value() if callable(value) else value
 454 |         ctx["submit_buttons_extra"] = [self.get_back_button()]
 455 |         ctx["submit_buttons"] = [
 456 |             Button(color=self.action_confirm_color, label=self.action_confirm_label)
 457 |         ]
 458 |         return ctx
