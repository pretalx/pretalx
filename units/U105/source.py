  39 |     @staticmethod
  40 |     def _is_active(sender, receiver):
  41 |         # Find the Django application this belongs to
  42 |         searchpath = receiver.__module__
  43 |         core_module = any(searchpath.startswith(cm) for cm in settings.CORE_MODULES)
  44 |         # Only fire receivers from active plugins and core modules
  45 |         if core_module:
  46 |             return True
  47 |         # Short out on events without plugins
  48 |         if sender and not sender.plugin_list:
  49 |             return False
  50 |         if sender:
  51 |             app = None
  52 |             while True:
  53 |                 app = app_cache.get(searchpath)
  54 |                 if "." not in searchpath or app:
  55 |                     break
  56 |                 searchpath, _ = searchpath.rsplit(".", 1)
  57 |             return app and app.name in sender.plugin_list
  58 |         return False
