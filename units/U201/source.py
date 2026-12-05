  83 | def event_talk_urls(event):
  84 |     for talk in event.talks:
  85 |         yield talk.urls.public
  86 |         yield talk.urls.ical
  87 | 
  88 |         for resource in talk.public_resources:
  89 |             if resource.resource and resource.resource.url:
  90 |                 yield resource.resource.url
