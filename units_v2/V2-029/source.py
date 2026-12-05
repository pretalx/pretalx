  43 | def i18n_string(data, locales):
  44 |     """Normalize ``data`` to a :class:`LazyI18nString` covering ``locales``.
  45 | 
  46 |     Accepts a plain string, a dict, or a lazy/translatable string. Missing
  47 |     locale entries are filled by running the English source through
  48 |     ``gettext`` under each target locale, so values authored in English in the
  49 |     CfP editor automatically pick up existing translations.
  50 |     """
  51 |     if isinstance(data, LazyI18nString):
  52 |         return data
  53 |     data = deepcopy(data)
  54 |     with language("en"):
  55 |         if isinstance(data, Promise):
  56 |             data = str(data)
  57 |         if isinstance(data, str):
  58 |             data = {"en": str(data)}
  59 |         elif not isinstance(data, dict):
  60 |             data = {"en": ""}
  61 |         english = data.get("en", "")
  62 | 
  63 |     for locale in locales:
  64 |         if locale != "en" and not data.get(locale):
  65 |             with language(locale):
  66 |                 data[locale] = gettext(english)
  67 |     return LazyI18nString(data)
