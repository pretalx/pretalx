 131 |     def render_result(self, user, kind, error):
 132 |         target_email = None
 133 |         if user and not error:
 134 |             target_email = user.pending_email if kind == KIND_CHANGE else user.email
 135 |         context = self.get_context_data(
 136 |             error=error, kind=kind, target_email=target_email
 137 |         )
 138 |         return self.render_to_response(context)
