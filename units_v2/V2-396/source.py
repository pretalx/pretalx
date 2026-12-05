 723 |     @cached_property
 724 |     def signup_places_left(self) -> int | None:
 725 |         capacity = self.effective_signup_capacity
 726 |         if capacity is None:
 727 |             return None
 728 |         return max(capacity - self.confirmed_signup_count, 0)
