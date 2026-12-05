# U045 (activitylog_object_parts) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import FieldDoesNotExist
from django.db.models import CharField, ForeignKey, ManyToManyField
from django.db.models.fields.related import ManyToOneRel
from pretalx.common import log as log_mod


pytestmark = pytest.mark.unit


def test_activitylog_object_parts_covers_all_model_and_fallback_branches(monkeypatch):
    class _Sub:
        pass

    class _SubComment:
        pass

    class _Review:
        pass

    class _Question:
        pass

    class _AnswerOption:
        pass

    class _Answer:
        pass

    class _CfP:
        pass

    class _MailTemplate:
        pass

    class _QueuedMail:
        pass

    class _SpeakerProfile:
        pass

    class _Event:
        pass

    monkeypatch.setattr(log_mod, "Submission", _Sub)
    monkeypatch.setattr(log_mod, "SubmissionComment", _SubComment)
    monkeypatch.setattr(log_mod, "Review", _Review)
    monkeypatch.setattr(log_mod, "Question", _Question)
    monkeypatch.setattr(log_mod, "AnswerOption", _AnswerOption)
    monkeypatch.setattr(log_mod, "Answer", _Answer)
    monkeypatch.setattr(log_mod, "CfP", _CfP)
    monkeypatch.setattr(log_mod, "MailTemplate", _MailTemplate)
    monkeypatch.setattr(log_mod, "QueuedMail", _QueuedMail)
    monkeypatch.setattr(log_mod, "SpeakerProfile", _SpeakerProfile)
    monkeypatch.setattr(log_mod, "Event", _Event)
    monkeypatch.setattr(log_mod, "_submission_label_text", lambda sub: "Proposal")

    sub_obj = _Sub()
    sub_obj.orga_urls = SimpleNamespace(
        base="/orga/sub/1", comments="/orga/sub/1/comments", reviews="/orga/sub/1/reviews"
    )
    sub_obj.title = "My Talk"

    sub_comment = _SubComment()
    sub_comment.submission = sub_obj
    sub_comment.pk = 7

    review = _Review()
    review.submission = sub_obj

    question = _Question()
    question.urls = SimpleNamespace(base="/orga/q/1")
    question.question = "Bio?"

    answer_option = _AnswerOption()
    answer_option.question = question

    answer_with_sub = _Answer()
    answer_with_sub.submission = sub_obj
    answer_with_sub.question = question

    answer_without_sub = _Answer()
    answer_without_sub.submission = None
    answer_without_sub.question = question

    cfp = _CfP()
    cfp.urls = SimpleNamespace(text="/orga/cfp")

    mail_tpl = _MailTemplate()
    mail_tpl.urls = SimpleNamespace(base="/orga/tpl/1")
    mail_tpl.subject = "Welcome"

    queued_mail = _QueuedMail()
    queued_mail.urls = SimpleNamespace(base="/orga/mail/1")
    queued_mail.subject = "Hello"

    speaker = _SpeakerProfile()
    speaker.orga_urls = SimpleNamespace(base="/orga/speaker/1")
    speaker.get_display_name = lambda: "Ada"

    event = _Event()
    event.orga_urls = SimpleNamespace(base="/orga/event")
    event.name = "PyCon"

    cases = [
        (sub_obj, ("Proposal", "/orga/sub/1", "My Talk")),
        (sub_comment, ("Proposal", "/orga/sub/1/comments#comment-7", "My Talk")),
        (review, ("Proposal", "/orga/sub/1/reviews", "My Talk")),
        (question, ("Custom field", "/orga/q/1", "Bio?")),
        (answer_option, ("Custom field", "/orga/q/1", "Bio?")),
        (answer_with_sub, ("Response to custom field", "/orga/sub/1", "Bio?")),
        (answer_without_sub, ("Response to custom field", "/orga/q/1", "Bio?")),
        (cfp, ("", "/orga/cfp", "Call for Proposals")),
        (mail_tpl, ("Email template", "/orga/tpl/1", "Welcome")),
        (queued_mail, ("Email", "/orga/mail/1", "Hello")),
        (speaker, ("Speaker", "/orga/speaker/1", "Ada")),
        (event, ("Event", "/orga/event", "PyCon")),
    ]

    for obj, expected in cases:
        text, url, link_text = log_mod.activitylog_object_parts(
            SimpleNamespace(content_object=obj)
        )
        assert (str(text), url, str(link_text)) == expected

    # Generic fallback with URL and empty str(obj) -> link_text falls back to url
    class EmptyStr:
        def __str__(self):
            return ""

    monkeypatch.setattr(
        log_mod, "generic_object_url", lambda o: "/generic/1" if isinstance(o, EmptyStr) else ""
    )
    assert log_mod.activitylog_object_parts(SimpleNamespace(content_object=EmptyStr())) == (
        "",
        "/generic/1",
        "/generic/1",
    )
    assert log_mod.activitylog_object_parts(SimpleNamespace(content_object="other")) == (
        "",
        "",
        "",
    )
