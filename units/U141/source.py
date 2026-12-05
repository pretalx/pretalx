 701 |     def __init__(
 702 |         self,
 703 |         *args,
 704 |         user=None,
 705 |         locales=None,
 706 |         locale=None,
 707 |         timezone=None,
 708 |         organiser=None,
 709 |         copy_from_event=None,
 710 |         **kwargs,
 711 |     ):
 712 |         super().__init__(*args, **kwargs)
 713 |         self.grouped_plugins = get_all_plugins_grouped()
 714 |         all_plugins = []
 715 |         choices = []
 716 |         for (_category_key, category_label), plugins in self.grouped_plugins.items():
 717 |             all_plugins.extend(plugins)
 718 |             choices.append(
 719 |                 (category_label, [(plugin.module, plugin.name) for plugin in plugins])
 720 |             )
 721 |         if not all_plugins:
 722 |             return
 723 |         initial_plugins = []
 724 |         if copy_from_event:
 725 |             available_modules = {p.module for p in all_plugins}
 726 |             initial_plugins = [
 727 |                 p for p in copy_from_event.plugin_list if p in available_modules
 728 |             ]
 729 |         self.fields["plugins"] = forms.MultipleChoiceField(
 730 |             label=_("Plugins"),
 731 |             required=False,
 732 |             choices=choices,
 733 |             initial=initial_plugins,
 734 |             widget=PluginSelectWidget(plugins=all_plugins),
 735 |         )
