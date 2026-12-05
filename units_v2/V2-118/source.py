  68 |     def optgroups(self, name, value, attrs=None):
  69 |         official = []
  70 |         community = []
  71 |         for index, (option_value, option_label) in enumerate(self.choices):
  72 |             language = settings.LANGUAGES_INFORMATION[option_value]
  73 |             group = official if language.get("official") else community
  74 |             group.append(
  75 |                 self.create_option(
  76 |                     name,
  77 |                     option_value,
  78 |                     option_label,
  79 |                     str(option_value) in value,
  80 |                     index,
  81 |                     attrs=attrs,
  82 |                 )
  83 |             )
  84 |         groups = []
  85 |         for label, options in (
  86 |             (self.official_group_label, official),
  87 |             (self.community_label, community),
  88 |         ):
  89 |             if options:
  90 |                 groups.append((str(label), options, len(groups)))
  91 |         return groups
