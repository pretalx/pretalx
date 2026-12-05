  62 |     def __init__(self, *args, order_by=None, **kwargs):
  63 |         self.order_function_lookup = {}
  64 |         if isinstance(order_by, dict):
  65 |             self.order_function_lookup = dict(order_by)
  66 |             order_by = list(order_by)
  67 |         elif order_by:
  68 |             if not isinstance(order_by, (list, tuple)):
  69 |                 order_by = (order_by,)
  70 |             plain_order_by = []
  71 |             for key in order_by:
  72 |                 if isinstance(key, str):
  73 |                     plain_order_by.append(key)
  74 |                     continue
  75 | 
  76 |                 lookup = key
  77 |                 while isinstance(lookup.source_expressions[0], Transform):
  78 |                     lookup = lookup.source_expressions[0]
  79 | 
  80 |                 plain_field = lookup.source_expressions[0].name
  81 |                 self.order_function_lookup[plain_field] = key
  82 |                 plain_order_by.append(plain_field)
  83 |             order_by = plain_order_by
  84 | 
  85 |         super().__init__(*args, order_by=order_by, **kwargs)
