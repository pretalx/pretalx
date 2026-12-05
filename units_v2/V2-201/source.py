  93 | def event_speaker_urls(event):
  94 |     for speaker in event.speakers:
  95 |         yield speaker.urls.public
  96 |         yield speaker.urls.talks_ical
