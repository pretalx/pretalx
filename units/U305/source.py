 196 | def submission_state_facets(event, *, usable_states=None):
 197 |     """Counts of submissions per state plus per pending state.
 198 | 
 199 |     Returns ``{state_value: count, "pending_state__<value>": count}``.
 200 |     Both buckets honour ``usable_states`` so a "Pending accepted" total
 201 |     that included submissions in unrelated states would not mislead.
 202 |     """
 203 |     qs = event.submissions.all()
 204 |     if usable_states:
 205 |         qs = qs.filter(state__in=usable_states)
 206 |     counts = submission_field_counts(qs, "state")
 207 |     counts.update(
 208 |         {
 209 |             f"pending_state__{value}": count
 210 |             for value, count in submission_field_counts(
 211 |                 qs.filter(pending_state__isnull=False), "pending_state"
 212 |             ).items()
 213 |         }
 214 |     )
 215 |     return counts
