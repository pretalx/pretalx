 143 |     @classmethod
 144 |     def union(cls, availabilities: list["Availability"]) -> list["Availability"]:
 145 |         """Return the minimal list of Availability objects which are covered by
 146 |         at least one given Availability."""
 147 |         availabilities = list(availabilities)
 148 |         if not availabilities:
 149 |             return []
 150 | 
 151 |         availabilities = sorted(availabilities, key=lambda avail: avail.start)
 152 |         result = [availabilities[0]]
 153 |         availabilities = availabilities[1:]
 154 | 
 155 |         for avail in availabilities:
 156 |             if avail.overlaps(result[-1], False):
 157 |                 result[-1] = result[-1].merge_with(avail)
 158 |             else:
 159 |                 result.append(avail)
 160 | 
 161 |         return result
