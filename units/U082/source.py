 239 | def _overlapping_pks(entries, subset_pks):
 240 |     """Yield pks from ``entries`` that overlap another entry.
 241 | 
 242 |     With ``subset_pks=None``, yields both pks of every overlapping pair
 243 |     (full pairwise scan). With a ``subset_pks`` set, yields only those pks
 244 |     in the subset that overlap anything — each yielded at most once.
 245 |     """
 246 |     if subset_pks is None:
 247 |         for i, (pk_a, start_a, end_a) in enumerate(entries):
 248 |             for pk_b, start_b, end_b in entries[i + 1 :]:
 249 |                 if start_a < end_b and start_b < end_a:
 250 |                     yield pk_a
 251 |                     yield pk_b
 252 |         return
 253 |     for pk_a, start_a, end_a in entries:
 254 |         if pk_a not in subset_pks:
 255 |             continue
 256 |         for pk_b, start_b, end_b in entries:
 257 |             if pk_b == pk_a:
 258 |                 continue
 259 |             if start_a < end_b and start_b < end_a:
 260 |                 yield pk_a
 261 |                 break
