 196 |     def get_context_data(self, **kwargs):
 197 |         result = super().get_context_data(**kwargs)
 198 |         if self.action == "detail":
 199 |             result["pending_email_expired"] = pending_email_expired(self.object)
 200 |             result["teams"] = self.object.teams.prefetch_related(
 201 |                 "organiser", "limit_events", "organiser__events"
 202 |             )
 203 |             result["submissions"] = (
 204 |                 Submission.objects.with_scopes_disabled()
 205 |                 .filter(speakers__user=self.object)
 206 |                 .select_related("event")
 207 |             )
 208 |             result["tablist"] = {
 209 |                 "teams": _("Teams"),
 210 |                 "submissions": _("Proposals"),
 211 |                 **self.history_tablist,
 212 |             }
 213 |             result["history_with_objects"] = True
 214 |             result["history_show_event"] = True
 215 |         return result
