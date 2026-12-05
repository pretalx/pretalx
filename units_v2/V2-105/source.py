  14 | def get_language_scores():
  15 |     localedir = settings.LOCALE_PATHS[0]
  16 |     pot = polib.pofile(str(localedir / "django.pot"))
  17 |     pot_ids = {(entry.msgid, entry.msgctxt) for entry in pot}
  18 |     total = len(pot_ids)
  19 |     percentages = {}
  20 | 
  21 |     for lang_code in settings.LANGUAGES_INFORMATION:
  22 |         if lang_code == "en":
  23 |             percentages[lang_code] = 100
  24 |             continue
  25 |         locale = to_locale(lang_code)
  26 |         mo_path = gettext_module.find("django", localedir=localedir, languages=[locale])
  27 |         if not mo_path:
  28 |             percentages[lang_code] = 0
  29 |             continue
  30 |         po = polib.pofile(str(Path(mo_path).with_suffix(".po")))
  31 |         translated = sum(
  32 |             1
  33 |             for entry in po.translated_entries()
  34 |             if (entry.msgid, entry.msgctxt) in pot_ids
  35 |         )
  36 |         percentages[lang_code] = round(translated / total * 100)
  37 |     return percentages
