from types import SimpleNamespace

import pytest
from django.core.exceptions import FieldDoesNotExist
from django.db.models import CharField, ForeignKey, ManyToManyField
from django.db.models.fields.related import ManyToOneRel

from pretalx.common import log as log_mod

pytestmark = pytest.mark.unit


def test_settings_keys_extracts_json_and_hierarkey_fields():
    class FormWithFields:
        class Meta:
            json_fields = {"theme": "display_settings", "color": "display_settings"}
            hierarkey_fields = ("mail_from", "reply_to")

    class EmptyForm:
        class Meta:
            pass

    assert log_mod.settings_keys() == []
    assert log_mod.settings_keys(FormWithFields, EmptyForm) == [
        "display_settings.theme",
        "display_settings.color",
        "settings.mail_from",
        "settings.reply_to",
    ]


def test_settings_snapshot_handles_json_defaults_and_hierarkey(monkeypatch):
    class SettingsForm:
        class Meta:
            json_fields = {
                "existing": "display_settings",
                "missing": "display_settings",
                "from_none": "empty_json",
            }
            hierarkey_fields = ("custom_flag",)

    monkeypatch.setattr(
        log_mod, "serialize_setting_value", lambda val, locales: f"{val}:{locales}"
    )

    obj = SimpleNamespace(
        locales=["en"],
        settings=SimpleNamespace(custom_flag="yes"),
        get_instance_data=lambda: {
            "display_settings": {"existing": "dark", "untouched": 123},
            "empty_json": None,
        },
        _meta=SimpleNamespace(
            get_field=lambda path: SimpleNamespace(
                default=lambda: {"missing": "default-val", "from_none": "none-default"}
            )
        ),
    )

    snapshot = log_mod.settings_snapshot(obj, SettingsForm)

    assert snapshot["display_settings.existing"] == "dark"
    assert snapshot["display_settings.missing"] == "default-val"
    assert snapshot["empty_json.from_none"] == "none-default"
    assert snapshot["settings.custom_flag"] == "yes:['en']"
    assert snapshot["display_settings"] == {"untouched": 123}
    assert snapshot["empty_json"] == {}


def test_resolve_log_changes_returns_none_for_missing_data_changes_or_object():
    assert log_mod.resolve_log_changes(SimpleNamespace(data=None)) is None
    assert log_mod.resolve_log_changes(SimpleNamespace(data={"changes": {}})) is None
    assert (
        log_mod.resolve_log_changes(
            SimpleNamespace(data={"changes": {"a": {"old": 1}}}, content_object=None)
        )
        is None
    )


def test_resolve_log_changes_covers_all_key_and_field_branches(monkeypatch):
    class DummyObj:
        available_content_locales = [("en", "English"), ("de", "Deutsch")]

        class _meta:
            @staticmethod
            def get_field(key):
                if key == "fk":
                    return ForeignKey("auth.User", on_delete=lambda *a: None, verbose_name="User FK")
                if key == "m2m":
                    return ManyToManyField("auth.User", verbose_name="Users M2M")
                if key == "rel":
                    fk_field = ForeignKey("auth.User", on_delete=lambda *a: None)
                    fk_field.model = SimpleNamespace(
                        _meta=SimpleNamespace(verbose_name_plural="Related items")
                    )
                    rel = ManyToOneRel(
                        fk_field,
                        SimpleNamespace(
                            _meta=SimpleNamespace(verbose_name_plural="Related items")
                        ),
                        "id",
                    )
                    return rel
                if key == "title":
                    return CharField(verbose_name="Title")
                raise FieldDoesNotExist()

    monkeypatch.setattr(
        log_mod,
        "settings_form_fields",
        lambda: {
            DummyObj: {
                "locales": SimpleNamespace(label="Locales"),
                "other_form": SimpleNamespace(label="Other Form"),
            }
        },
    )
    monkeypatch.setattr(
        log_mod, "get_locale_name", lambda code, names: f"{names[code]} ({code})"
    )
    monkeypatch.setattr(log_mod, "resolve_foreign_key", lambda f, v: f"fk:{v}")
    monkeypatch.setattr(log_mod, "resolve_many_to_many", lambda f, v: f"m2m:{v}")

    question_obj = SimpleNamespace(question="What is your role?")

    class QuestionQuery:
        def __init__(self, pk):
            self.pk = pk

        def first(self):
            return question_obj if self.pk == "1" else None

    event = SimpleNamespace(questions=SimpleNamespace(filter=lambda pk: QuestionQuery(pk)))
    activitylog = SimpleNamespace(
        content_object=DummyObj(),
        event=event,
        data={
            "changes": {
                "ignored": {"old": "", "new": None},
                "question-1": {"old": "a", "new": "b"},
                "question-99": {"old": "x", "new": "y"},
                "locales": {"old": ["en"], "new": ["de"]},
                "other_form": {"old": "1", "new": "2"},
                "settings.mail_from": {"old": "a@b", "new": "c@d"},
                "fk": {"old": 1, "new": 2},
                "m2m": {"old": [1], "new": [2]},
                "rel": {"old": "r1", "new": "r2"},
                "title": {"old": "Old", "new": "New"},
                "user_email": {"old": "old@x", "new": "new@x"},
                "unknown_key": {"old": "u1", "new": "u2"},
            }
        },
    )

    result = log_mod.resolve_log_changes(activitylog)

    assert "ignored" not in result
    assert result["question-1"]["question"] is question_obj
    assert result["question-1"]["label"] == "What is your role?"
    assert "label" not in result["question-99"]
    assert result["locales"]["choices"] == {
        "en": "English (en)",
        "de": "Deutsch (de)",
    }
    assert result["other_form"]["label"] == "Other Form"
    assert result["settings.mail_from"]["label"] == "Mail from"
    assert result["fk"]["old_display"] == "fk:1"
    assert result["fk"]["new_display"] == "fk:2"
    assert result["m2m"]["old_display"] == "m2m:[1]"
    assert result["m2m"]["new_display"] == "m2m:[2]"
    assert result["rel"]["label"] == "Related items"
    assert result["title"]["label"] == "Title"
    assert result["user_email"]["label"] == log_mod.EXTRA_CHANGE_LABELS["user_email"]
    assert result["unknown_key"]["label"] == "Unknown_key"

    # Also cover question-* when activitylog.event is None
    al_no_event = SimpleNamespace(
        content_object=DummyObj(),
        event=None,
        data={"changes": {"question-1": {"old": "a", "new": "b"}}},
    )
    assert log_mod.resolve_log_changes(al_no_event) == {
        "question-1": {"old": "a", "new": "b"}
    }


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
