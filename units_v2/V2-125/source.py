  66 | def copy_slot(slot, *, schedule, save=True):
  67 |     """Create a new slot in ``schedule`` cloning every field of ``slot``."""
  68 |     new_slot = TalkSlot(schedule=schedule)
  69 |     for field in slot._meta.fields:
  70 |         if field.name in ("id", "schedule"):
  71 |             continue
  72 |         setattr(new_slot, field.attname, getattr(slot, field.attname))
  73 |     if save:
  74 |         new_slot.save()
  75 |     return new_slot
