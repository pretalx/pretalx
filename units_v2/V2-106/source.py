  23 | def get_all_plugins(event=None):
  24 |     """Return the PretalxPluginMeta classes of all plugins found in the
  25 |     installed Django apps, sorted by highlight status and name. If an
  26 |     event is provided, only plugins available for that event are returned.
  27 | 
  28 |     Each plugin meta class will have a `highlighted` attribute set based on
  29 |     the HIGHLIGHTED_PLUGINS setting."""
  30 |     plugins = []
  31 |     highlighted_plugins = settings.HIGHLIGHTED_PLUGINS
  32 |     for app in apps.get_app_configs():
  33 |         if getattr(app, "PretalxPluginMeta", None):
  34 |             meta = app.PretalxPluginMeta
  35 |             meta.module = app.name
  36 |             meta.app = app
  37 |             meta.highlighted = meta.module in highlighted_plugins
  38 | 
  39 |             if event and hasattr(app, "is_available") and not app.is_available(event):
  40 |                 continue
  41 | 
  42 |             plugins.append(meta)
  43 |     return sorted(plugins, key=plugin_sort_key)
