 518 |     def _merge_ordering(self, new_ordering, saved_ordering):
 519 |         """Merge new column click ordering with saved multi-column ordering.
 520 | 
 521 |         When user clicks a column header, we receive the new primary sort."""
 522 |         new_ordering = [s for s in (new_ordering or []) if s]
 523 |         saved_ordering = [s for s in (saved_ordering or []) if s]
 524 |         if not saved_ordering or not new_ordering:
 525 |             return new_ordering
 526 |         if len(new_ordering) > 1 or len(saved_ordering) == 1:
 527 |             return new_ordering[:MAX_SORT_LEVELS]
 528 |         return [new_ordering[0], *saved_ordering[1:]][:MAX_SORT_LEVELS]
