 134 |     def build_room(self):
 135 |         name = " ".join(
 136 |             [
 137 |                 clr
 138 |                 for clr in re.split(r"([A-Z][a-z]*\d*)", self.fake.color_name())
 139 |                 if clr
 140 |             ]
 141 |         )
 142 |         return Room.objects.create(
 143 |             event=self.event, name=f"{name} Room", position=self.fake.random_digit()
 144 |         )
