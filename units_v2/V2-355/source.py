 899 |     def get_context_data(self, **kwargs):
 900 |         context = super().get_context_data(**kwargs)
 901 |         context["submit_buttons"] = [Button(name="action", value="save")]
 902 |         if self.next_unanonymised:
 903 |             context["submit_buttons"] += [
 904 |                 Button(
 905 |                     name="action",
 906 |                     value="next",
 907 |                     label=_("Save and go to next unanonymised"),
 908 |                     color="secondary",
 909 |                 )
 910 |             ]
 911 |         return context
