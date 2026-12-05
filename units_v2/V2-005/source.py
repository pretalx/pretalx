 504 | def activitylog_object_parts(activitylog: ActivityLog):
 505 |     url = ""
 506 |     text = ""
 507 |     link_text = ""
 508 |     if isinstance(activitylog.content_object, Submission):
 509 |         url = activitylog.content_object.orga_urls.base
 510 |         link_text = escape(activitylog.content_object.title)
 511 |         text = _submission_label_text(activitylog.content_object)
 512 |     elif isinstance(activitylog.content_object, SubmissionComment):
 513 |         url = (
 514 |             activitylog.content_object.submission.orga_urls.comments
 515 |             + f"#comment-{activitylog.content_object.pk}"
 516 |         )
 517 |         link_text = escape(activitylog.content_object.submission.title)
 518 |         text = _submission_label_text(activitylog.content_object.submission)
 519 |     elif isinstance(activitylog.content_object, Review):
 520 |         url = activitylog.content_object.submission.orga_urls.reviews
 521 |         link_text = escape(activitylog.content_object.submission.title)
 522 |         text = _submission_label_text(activitylog.content_object.submission)
 523 |     elif isinstance(activitylog.content_object, Question):
 524 |         url = activitylog.content_object.urls.base
 525 |         link_text = escape(activitylog.content_object.question)
 526 |         text = _("Custom field")
 527 |     elif isinstance(activitylog.content_object, AnswerOption):
 528 |         url = activitylog.content_object.question.urls.base
 529 |         link_text = escape(activitylog.content_object.question.question)
 530 |         text = _("Custom field")
 531 |     elif isinstance(activitylog.content_object, Answer):
 532 |         if activitylog.content_object.submission:
 533 |             url = activitylog.content_object.submission.orga_urls.base
 534 |         else:
 535 |             url = activitylog.content_object.question.urls.base
 536 |         link_text = escape(activitylog.content_object.question.question)
 537 |         text = _("Response to custom field")
 538 |     elif isinstance(activitylog.content_object, CfP):
 539 |         url = activitylog.content_object.urls.text
 540 |         link_text = _("Call for Proposals")
 541 |     elif isinstance(activitylog.content_object, MailTemplate):
 542 |         url = activitylog.content_object.urls.base
 543 |         text = _("Email template")
 544 |         link_text = escape(activitylog.content_object.subject)
 545 |     elif isinstance(activitylog.content_object, QueuedMail):
 546 |         url = activitylog.content_object.urls.base
 547 |         text = _("Email")
 548 |         link_text = escape(activitylog.content_object.subject)
 549 |     elif isinstance(activitylog.content_object, SpeakerProfile):
 550 |         url = activitylog.content_object.orga_urls.base
 551 |         text = _("Speaker")
 552 |         link_text = escape(activitylog.content_object.get_display_name())
 553 |     elif isinstance(activitylog.content_object, Event):
 554 |         url = activitylog.content_object.orga_urls.base
 555 |         text = _("Event")
 556 |         link_text = escape(activitylog.content_object.name)
 557 |     elif url := generic_object_url(activitylog.content_object):
 558 |         link_text = escape(str(activitylog.content_object))
 559 |     link_text = link_text or url
 560 |     return text, url, link_text
