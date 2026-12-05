 346 | def update_unreleased_schedule_changes(event, value=None):
 347 |     cache_key = "has_unreleased_schedule_changes"
 348 |     if value is None:
 349 |         invalidate_cached_schedule_changes(event.wip_schedule)
 350 |         value = _get_boolean_changes(event.wip_schedule)
 351 |     event.cache.set(cache_key, value, 24 * 60 * 60)
