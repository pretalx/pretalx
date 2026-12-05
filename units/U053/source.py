 205 |     def get_attention_items(self, can_change_settings, counts):
 206 |         event = self.request.event
 207 |         items = []
 208 |         if can_change_settings and not event.is_public:
 209 |             items.append({"type": "live"})
 210 |         blocker = (
 211 |             access_code_blocker(event)
 212 |             if can_change_settings and event.cfp.is_open
 213 |             else None
 214 |         )
 215 |         if blocker == "track":
 216 |             items.append(
 217 |                 {
 218 |                     "text": _(
 219 |                         "Your CfP is open, but every track requires an access code, so nobody can submit a proposal without one."
 220 |                     ),
 221 |                     "url": event.cfp.urls.tracks,
 222 |                     "action": _("Tracks"),
 223 |                     "warning": True,
 224 |                 }
 225 |             )
 226 |         elif blocker:
 227 |             items.append(
 228 |                 {
 229 |                     "text": _(
 230 |                         "Your CfP is open, but nobody can submit a proposal without an access code."
 231 |                     ),
 232 |                     "url": event.cfp.urls.types,
 233 |                     "action": _("Session types"),
 234 |                     "warning": True,
 235 |                 }
 236 |             )
 237 |         if self.reviews_missing:
 238 |             items.append(
 239 |                 {
 240 |                     "count": self.reviews_missing,
 241 |                     "text": ngettext_lazy(
 242 |                         "proposal is waiting for your review",
 243 |                         "proposals are waiting for your review",
 244 |                         self.reviews_missing,
 245 |                     ),
 246 |                     "url": event.orga_urls.reviews,
 247 |                     "action": _("Review now"),
 248 |                 }
 249 |             )
 250 |         if counts["pending"]:
 251 |             states = "&".join(
 252 |                 f"state=pending_state__{state}"
 253 |                 for state, __ in SubmissionStates.choices
 254 |                 if state != SubmissionStates.DRAFT
 255 |             )
 256 |             items.append(
 257 |                 {
 258 |                     "count": counts["pending"],
 259 |                     "text": ngettext_lazy(
 260 |                         "submission has pending changes",
 261 |                         "submissions have pending changes",
 262 |                         counts["pending"],
 263 |                     ),
 264 |                     "url": event.orga_urls.submissions + f"?{states}",
 265 |                     "action": _("See changes"),
 266 |                 }
 267 |             )
 268 |         if counts["accepted"]:
 269 |             items.append(
 270 |                 {
 271 |                     "count": counts["accepted"],
 272 |                     "text": ngettext_lazy(
 273 |                         "session is still unconfirmed",
 274 |                         "sessions are still unconfirmed",
 275 |                         counts["accepted"],
 276 |                     ),
 277 |                     "url": event.orga_urls.submissions
 278 |                     + f"?state={SubmissionStates.ACCEPTED}",
 279 |                     "action": _("Show"),
 280 |                 }
 281 |             )
 282 |         if self.request.user.has_perm("mail.list_queuedmail", event):
 283 |             outbox_count = outbox_mails(event).count()
 284 |             if outbox_count:
 285 |                 items.append(
 286 |                     {
 287 |                         "count": outbox_count,
 288 |                         "text": ngettext_lazy(
 289 |                             "email is waiting in the outbox",
 290 |                             "emails are waiting in the outbox",
 291 |                             outbox_count,
 292 |                         ),
 293 |                         "url": event.orga_urls.outbox,
 294 |                         "action": _("Show"),
 295 |                     }
 296 |                 )
 297 |         return items
