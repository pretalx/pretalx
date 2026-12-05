   7 | def apply_plugin_changes(event, modules) -> None:
   8 |     """Fire install/uninstall hooks and persist ``modules`` as ``event.plugins``."""
   9 |     plugins_active = set(event.plugin_list)
  10 |     available = {plugin.module: plugin for plugin in get_all_plugins(event)}
  11 |     target = set(modules) & (available.keys() | plugins_active)
  12 |     if target == plugins_active:
  13 |         return
  14 | 
  15 |     for module in target - plugins_active:
  16 |         if hasattr(available[module].app, "installed"):
  17 |             available[module].app.installed(event)
  18 |     for module in plugins_active - target:
  19 |         if module in available and hasattr(available[module].app, "uninstalled"):
  20 |             available[module].app.uninstalled(event)
  21 | 
  22 |     event.plugins = ",".join(target)
  23 |     event.save(update_fields=["plugins"])
