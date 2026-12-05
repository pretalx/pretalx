  27 |     def __init__(
  28 |         self,
  29 |         *args,
  30 |         event,
  31 |         user,
  32 |         table_class,
  33 |         table=None,
  34 |         require_name=False,
  35 |         can_save=False,
  36 |         form_id="",
  37 |         **kwargs,
  38 |     ):
  39 |         self.event = event
  40 |         self.user = user
  41 |         self.table_class = table_class
  42 |         super().__init__(*args, **kwargs)
  43 |         if not require_name and can_save:
  44 |             self.fields["save"] = forms.BooleanField(
  45 |                 label=_("Save export"),
  46 |                 required=False,
  47 |                 help_text=_(
  48 |                     "You can re-run a saved export to download current data in the same format."
  49 |                 ),
  50 |             )
  51 |         saving = "save" in self.fields and (
  52 |             self.is_bound
  53 |             and self.fields["save"].widget.value_from_datadict(
  54 |                 self.data, self.files, self.add_prefix("save")
  55 |             )
  56 |         )
  57 |         self.fields["name"].required = require_name or not self.is_bound or saving
  58 |         self.serializers = get_table_serializers(event)
  59 |         self.fields["serializer"] = forms.ChoiceField(
  60 |             label=_("Export format"),
  61 |             choices=[
  62 |                 (identifier, serializer.verbose_name)
  63 |                 for identifier, serializer in self.serializers.items()
  64 |             ],
  65 |             widget=SegmentedRadioSelect,
  66 |             initial=self.instance.serializer or "csv",
  67 |         )
  68 |         posted_serializer = self.fields["serializer"].widget.value_from_datadict(
  69 |             self.data, self.files, self.add_prefix("serializer")
  70 |         )
  71 |         self.option_field_names = []
  72 |         options = self.instance.serializer_options or {}
  73 |         for serializer in self.serializers.values():
  74 |             for name, field in serializer.option_fields(event).items():
  75 |                 saved = options.get(name)
  76 |                 if saved is not None and (
  77 |                     not isinstance(field, forms.ChoiceField) or field.valid_value(saved)
  78 |                 ):
  79 |                     field.initial = saved
  80 |                 if self.is_bound and serializer.identifier != posted_serializer:
  81 |                     field.required = False
  82 |                 field_name = f"{serializer.identifier}_{name}"
  83 |                 self.fields[field_name] = field
  84 |                 self.option_field_names.append((serializer.identifier, field_name))
  85 | 
  86 |         self.live_table = table is not None
  87 |         self.table = table or self._build_table()
  88 |         self.from_list_url = self.is_bound and "filters" in self.data
  89 |         self.fresh_config = not self.is_bound and not self.instance.pk
  90 |         self.filter_data = self._get_filter_data()
  91 |         # The toolbar dialog renders no filter widgets, so an unbound form
  92 |         # for a live table skips building the (query-heavy) filterset.
  93 |         self.filterset = None
  94 |         if table is None or self.is_bound:
  95 |             self.filterset = build_filterset(
  96 |                 table_class, event, user, {}, form_id=form_id
  97 |             )
  98 |         if self.filterset:
  99 |             self.filterset.data = self.filter_data
 100 |             self.filterset.apply_initials = self.from_list_url or self.fresh_config
 101 |         self.columns = self._get_columns()
 102 |         self.ordering = self._get_ordering()
 103 |         self.columns_form = TablePreferencesForm(
 104 |             table=self.table, export=True, selected=self.columns, ordering=self.ordering
 105 |         )
