  23 |     def __init__(
  24 |         self,
  25 |         *,
  26 |         label="",
  27 |         color="",
  28 |         size="",
  29 |         icon="",
  30 |         extra_classes="",
  31 |         name="",
  32 |         value="",
  33 |         _type="",
  34 |         _id=None,
  35 |     ):
  36 |         self.label = label or self.label
  37 |         self.name = name
  38 |         self.value = value
  39 |         self.color = color or self.color
  40 |         self.size = size or self.size
  41 |         self.icon = icon or (self.icon if icon is not None else None)
  42 |         self.extra_classes = extra_classes
  43 |         self.type = _type or self._type
  44 |         self.id = _id
  45 |         self.template_context = (
  46 |             "label",
  47 |             "color",
  48 |             "size",
  49 |             "icon",
  50 |             "extra_classes",
  51 |             "name",
  52 |             "value",
  53 |             "type",
  54 |             "id",
  55 |         )
