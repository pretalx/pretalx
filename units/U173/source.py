  46 |     def _retrieve_parent(self, path, create=False):
  47 |         """Retrieve the parent dictionary for a given dotted path.
  48 | 
  49 |         Returns (parent_dict, final_key) tuple.
  50 |         If create=True, intermediate dicts will be created.
  51 |         Raises TypeError if encountering non-dict intermediate values when create=True.
  52 |         """
  53 |         keys = path.split(".")
  54 |         value = self.preferences
  55 | 
  56 |         for i, key in enumerate(keys[:-1]):
  57 |             if key in value and type(value[key]) is dict:
  58 |                 value = value[key]
  59 |             elif key in value:
  60 |                 if create:
  61 |                     err_path = ".".join(keys[: i + 1])
  62 |                     raise TypeError(
  63 |                         f"Key '{err_path}' is a leaf node; cannot assign new keys"
  64 |                     )
  65 |                 return None, keys[-1]
  66 |             elif create:
  67 |                 value = value.setdefault(key, {})
  68 |             else:
  69 |                 return None, keys[-1]
  70 | 
  71 |         return value, keys[-1]
