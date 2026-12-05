  28 |     def end_index(self):
  29 |         if not len(self.object_list):
  30 |             return 0
  31 |         return self.start_index() + len(self.object_list) - 1
