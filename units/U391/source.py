  47 | def recalculate_event_scores(event):
  48 |     for review in event.reviews.select_related(
  49 |         "submission__event", "submission__track"
  50 |     ):
  51 |         update_review_score(review)
