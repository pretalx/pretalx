  14 | def generic_event_prefetch():
  15 |     qualifying_paths = {
  16 |         "event": (Event, "event__cfp"),
  17 |         "submission": (Submission, "submission__event__cfp"),
  18 |         "question": (Question, "question__event__cfp"),
  19 |     }
  20 |     supplementary_paths = {"user": (User, "user")}
  21 | 
  22 |     models = []
  23 |     querysets = []
  24 |     for model in apps.get_models():
  25 |         targets = {
  26 |             field.name: field.related_model
  27 |             for field in model._meta.fields
  28 |             if field.is_relation
  29 |         }
  30 |         paths = [
  31 |             path
  32 |             for name, (target, path) in qualifying_paths.items()
  33 |             if targets.get(name) is target
  34 |         ]
  35 |         if not paths:
  36 |             continue
  37 |         paths += [
  38 |             path
  39 |             for name, (target, path) in supplementary_paths.items()
  40 |             if targets.get(name) is target
  41 |         ]
  42 |         models.append(model)
  43 |         querysets.append(model._base_manager.select_related(*paths))
  44 |     ContentType.objects.get_for_models(*models)
  45 |     return GenericPrefetch("content_object", querysets)
