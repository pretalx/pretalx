  42 | def apply_uploaded_options(*, question, options, replace):
  43 |     from i18nfield.strings import LazyI18nString, override  # noqa: PLC0415 -- slow import
  44 | 
  45 |     if not options:
  46 |         return
  47 | 
  48 |     if replace:
  49 |         with transaction.atomic():
  50 |             question.answers.all().delete()
  51 |             question.options.all().delete()
  52 |             for index, option in enumerate(options):
  53 |                 question.options.create(answer=option, position=index + 1)
  54 |         return
  55 | 
  56 |     existing_options = question.options.all()
  57 |     use_i18n = isinstance(options[0], LazyI18nString) and question.event.is_multilingual
  58 |     if use_i18n:
  59 |         existing_by_key = {str(opt.answer): opt for opt in existing_options}
  60 |     else:
  61 |         # Monolingual i18n strings with strings aren't equal, so we normalise.
  62 |         with override(question.event.locale):
  63 |             existing_by_key = {str(opt.answer): opt for opt in existing_options}
  64 |             options = [str(opt) for opt in options]
  65 | 
  66 |     new_option_data = []
  67 |     changed_options = []
  68 |     for index, option in enumerate(options):
  69 |         key = str(option)
  70 |         if key not in existing_by_key:
  71 |             new_option_data.append((option, index + 1))
  72 |         else:
  73 |             existing_option = existing_by_key[key]
  74 |             if existing_option.position != index + 1:
  75 |                 existing_option.position = index + 1
  76 |                 changed_options.append(existing_option)
  77 | 
  78 |     new_options = []
  79 |     if new_option_data:
  80 |         codes = AnswerOption.generate_unique_codes(
  81 |             len(new_option_data), question=question
  82 |         )
  83 |         for (option, position), code in zip(new_option_data, codes, strict=False):
  84 |             new_options.append(
  85 |                 AnswerOption(
  86 |                     question=question, answer=option, position=position, identifier=code
  87 |                 )
  88 |             )
  89 |     AnswerOption.objects.bulk_create(new_options)
  90 |     AnswerOption.objects.bulk_update(changed_options, ["position"])
