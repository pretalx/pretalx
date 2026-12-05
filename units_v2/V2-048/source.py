  79 | def find_slots(nodelist):
  80 |     """Slots of this component only – nested components own the ones inside them."""
  81 |     for node in nodelist:
  82 |         if isinstance(node, SlotNode):
  83 |             yield node
  84 |         elif not isinstance(node, ComponentNode):
  85 |             for attribute in node.child_nodelists:
  86 |                 child = getattr(node, attribute, None)
  87 |                 if child:
  88 |                     yield from find_slots(child)
