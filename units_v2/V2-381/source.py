  30 | def replace_question_options(*, question, options_data):
  31 |     """Replace all options of ``question`` with ``options_data``.
  32 | 
  33 |     ``options_data`` is a list of dicts of validated option attributes
  34 |     (``answer``, optionally ``position``, ``identifier``).
  35 |     """
  36 |     with transaction.atomic():
  37 |         question.options.all().delete()
  38 |         for option_data in options_data:
  39 |             question.options.create(**option_data)
