 463 |     def clean_options(self):
 464 |         # read uploaded file, return list of strings or list of i18n strings
 465 |         options = self.cleaned_data.get("options")
 466 |         if not options:
 467 |             return
 468 |         try:
 469 |             content = options.read().decode("utf-8")
 470 |         except (OSError, UnicodeDecodeError):
 471 |             raise forms.ValidationError(_("Could not read file.")) from None
 472 | 
 473 |         try:
 474 |             options = json.loads(content)
 475 |             if not isinstance(options, list):
 476 |                 raise TypeError(_("JSON file does not contain a list."))  # noqa: TRY301  -- caught as fallback to line-split
 477 |             if not all(isinstance(opt, dict) for opt in options):
 478 |                 raise TypeError(_("JSON file does not contain a list of objects."))  # noqa: TRY301  -- caught as fallback to line-split
 479 |             return [LazyI18nString(data=opt) for opt in options]
 480 |         except (ValueError, TypeError):
 481 |             options = content.split("\n")
 482 |             return [opt.strip() for opt in options if opt.strip()]
