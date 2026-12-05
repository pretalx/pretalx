 170 |     @cached_property
 171 |     def display_score(self) -> str:
 172 |         """Helper method to get a display string of the review's score."""
 173 |         if self.score is None:
 174 |             return "×"
 175 |         if int(self.score) == self.score:
 176 |             return str(int(self.score))
 177 |         return str(self.score)
