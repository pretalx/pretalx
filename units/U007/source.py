  32 | @register.simple_tag(takes_context=True)
  33 | def form_media(
  34 |     context, always_base=False, extra_js=None, extra_css=None, table_media=False
  35 | ):
  36 |     # The entire point of this tag is to make sure that all form media is merged
  37 |     # and then only added once per template. If this tag has been invoked before,
  38 |     # it’s a noop.
  39 |     singleton_key = "__form_media_only_once"
  40 |     flat_context = context.flatten()
  41 |     if flat_context.get(singleton_key):
  42 |         return ""
  43 |     context[singleton_key] = True
  44 | 
  45 |     media = forms.Media()
  46 |     for name, item in context.flatten().items():
  47 |         if isinstance(item, forms.BaseFormSet):
  48 |             # with suppress(StopIteration):
  49 |             try:
  50 |                 first_form = next(iter(item))
  51 |                 media += first_form.media
  52 |             except StopIteration:
  53 |                 with suppress(Exception):
  54 |                     media += item.empty_form.media
  55 |             media = DEFAULT_FORM_MEDIA + DEFAULT_FORMSET_MEDIA + media
  56 |         elif isinstance(item, forms.BaseForm):
  57 |             media += item.media
  58 |         elif isinstance(item, forms.Media):
  59 |             media += item
  60 |         elif isinstance(item, (list, set)) and item:
  61 |             first_item = next(iter(item))
  62 |             if first_item and isinstance(first_item, forms.BaseForm):
  63 |                 if name == "extra_forms":
  64 |                     # This is the only current case of inherently different forms
  65 |                     # provided in a list, as these are the result of plugin hooks.
  66 |                     for subitem in item:
  67 |                         if isinstance(subitem, forms.BaseForm):
  68 |                             media += subitem.media
  69 |                 else:
  70 |                     # For all other form lists, let's assume that they are formset-like,
  71 |                     # and all require the same media files.
  72 |                     media += first_item.media
  73 |     if always_base or media._js or media._css:  # noqa: SLF001 -- Django Media internal
  74 |         media = DEFAULT_FORM_MEDIA + media
  75 |     if table_media:
  76 |         table = context.get("table")
  77 |         # Table-less filter bars (history, bulk review, mail compose) put the
  78 |         # filterset into the context directly.
  79 |         if context.get("filterset") or getattr(table, "filterset", None):
  80 |             media += FILTER_MEDIA
  81 |         if table:
  82 |             media += DEFAULT_TABLE_MEDIA
  83 |             if getattr(table, "configuration_form", None):
  84 |                 media += table.configuration_form.media
  85 |             if getattr(table, "exportable", False):
  86 |                 media += table.export_form.media + table.export_form.columns_form.media
  87 |     if extra_js:
  88 |         media += forms.Media(
  89 |             js=[forms.Script(js, defer="") for js in extra_js.split(",")]
  90 |         )
  91 |     if extra_css:
  92 |         media += forms.Media(css={"all": extra_css.split(",")})
  93 |     return media
