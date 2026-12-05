  56 |     def page(self, number):
  57 |         number = self.validate_number(number)
  58 |         bottom = (number - 1) * self.per_page
  59 |         objects = list(self.object_list[bottom : bottom + self.per_page + 1])
  60 |         if not objects and number > 1:
  61 |             raise EmptyPage(self.error_messages["no_results"])
  62 |         has_next = len(objects) > self.per_page
  63 |         return self._get_page(objects[: self.per_page], number, self, has_next=has_next)
