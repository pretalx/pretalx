# U022 (resolve_log_changes) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from django.core.files import File
from django.core.files.base import ContentFile
from django.db.models import ManyToManyField
from django.utils.html import escape
from i18nfield.strings import LazyI18nString
from pretalx.common.language import get_locale_name
from pretalx.common.log import (
    activitylog_object_parts,
    resolve_log_changes,
    settings_form_fields,
    settings_keys,
    settings_snapshot,
)
from pretalx.common.models import ActivityLog
from pretalx.event.models import Event
from pretalx.person.models import SpeakerProfile
from tests.factories import (
    AnswerFactory,
    AnswerOptionFactory,
    EventFactory,
    MailTemplateFactory,
    QuestionFactory,
    QueuedMailFactory,
    ReviewFactory,
    RoomFactory,
    SubmissionCommentFactory,
    SubmissionFactory,
    TagFactory,
    TrackFactory,
    UserFactory,
)


def _make_form(json_fields=None, hierarkey_fields=None):
    attrs = {}
    if json_fields is not None:
        attrs["json_fields"] = json_fields
    if hierarkey_fields is not None:
        attrs["hierarkey_fields"] = hierarkey_fields
    return type("DynForm", (), {"Meta": type("Meta", (), attrs)})


@pytest.mark.django_db
def test_U022_BB_01():
    sub = SubmissionFactory()
    q = QuestionFactory(pk=12, event=sub.event, question="T-shirt size")
    log = ActivityLog(event=sub.event, content_object=sub, data={"changes": {"question-12": {"old": "S", "new": "M"}}})
    res = resolve_log_changes(log)
    assert res["question-12"]["question"] == q
    assert res["question-12"]["label"] == "T-shirt size"
    assert res["question-12"]["old"] == "S"
    assert res["question-12"]["new"] == "M"


@pytest.mark.django_db
def test_U022_BB_02():
    sub = SubmissionFactory()
    log = ActivityLog(event=sub.event, content_object=sub, data={"changes": {"question-999": {"old": "S", "new": "M"}}})
    res = resolve_log_changes(log)
    assert res["question-999"] == {"old": "S", "new": "M"}


@pytest.mark.django_db
def test_U022_BB_03():
    sub = SubmissionFactory()
    log = ActivityLog(event=None, content_object=sub, data={"changes": {"question-12": {"old": "S", "new": "M"}}})
    res = resolve_log_changes(log)
    assert "label" not in res["question-12"]


@pytest.mark.django_db
def test_U022_BB_04():
    event = EventFactory()
    key = next(k for k in settings_form_fields()[Event] if k not in ("locales", "content_locales"))
    log = ActivityLog(event=event, content_object=event, data={"changes": {key: {"old": "a@x.org", "new": "b@x.org"}}})
    res = resolve_log_changes(log)
    assert "form_field" in res[key]
    assert res[key]["label"] == res[key]["form_field"].label


@pytest.mark.django_db
def test_U022_BB_05():
    event = EventFactory()
    log = ActivityLog(event=event, content_object=event, data={"changes": {"locales": {"old": ["en"], "new": ["en", "de"]}}})
    res = resolve_log_changes(log)
    locale_names = dict(event.available_content_locales)
    assert res["locales"]["choices"] == {c: get_locale_name(c, locale_names) for c in locale_names}


@pytest.mark.django_db
def test_U022_BB_06():
    sub = SubmissionFactory()
    log = ActivityLog(event=sub.event, content_object=sub, data={"changes": {"display_settings.heading_font": {"old": "", "new": "Foo"}}})
    res = resolve_log_changes(log)
    assert res["display_settings.heading_font"]["label"] == "Heading font"


@pytest.mark.django_db
def test_U022_BB_07():
    sub = SubmissionFactory()
    t1 = TrackFactory(pk=1, event=sub.event, name="AI")
    t2 = TrackFactory(pk=2, event=sub.event, name="Web")
    log = ActivityLog(event=sub.event, content_object=sub, data={"changes": {"track": {"old": t1.pk, "new": t2.pk}}})
    res = resolve_log_changes(log)
    assert res["track"]["label"] == sub._meta.get_field("track").verbose_name
    assert res["track"]["old_display"] == "AI"
    assert res["track"]["new_display"] == "Web"


@pytest.mark.django_db
def test_U022_BB_08():
    sub = SubmissionFactory()
    tag1 = TagFactory(pk=1, event=sub.event, tag="T1")
    tag2 = TagFactory(pk=2, event=sub.event, tag="T2")
    log = ActivityLog(event=sub.event, content_object=sub, data={"changes": {"tags": {"old": [tag1.pk], "new": [tag1.pk, tag2.pk]}}})
    res = resolve_log_changes(log)
    assert isinstance(res["tags"]["field"], ManyToManyField)
    assert res["tags"]["old_display"] == "T1"
    assert res["tags"]["new_display"] == "T1, T2"


@pytest.mark.django_db
def test_U022_BB_09():
    q = QuestionFactory()
    log = ActivityLog(event=q.event, content_object=q, data={"changes": {"options": {"old": ["A"], "new": ["B"]}}})
    res = resolve_log_changes(log)
    rel = q._meta.get_field("options")
    assert res["options"]["label"] == rel.related_model._meta.verbose_name_plural


@pytest.mark.django_db
def test_U022_BB_10():
    sub = SubmissionFactory()
    log = ActivityLog(event=sub.event, content_object=sub, data={"changes": {"title": {"old": "A", "new": "B"}}})
    res = resolve_log_changes(log)
    assert res["title"]["label"] == sub._meta.get_field("title").verbose_name
    assert "old_display" not in res["title"]
    assert "new_display" not in res["title"]


@pytest.mark.django_db
def test_U022_BB_11():
    user = UserFactory()
    log = ActivityLog(content_object=user, data={"changes": {"user_email": {"old": "a", "new": "b"}, "foo_bar": {"old": "x", "new": "y"}}})
    res = resolve_log_changes(log)
    assert res["user_email"]["label"] == "Account email"
    assert res["foo_bar"]["label"] == "Foo_bar"


@pytest.mark.django_db
@pytest.mark.parametrize(
    "data, has_obj, expected",
    [
        (None, True, None),
        ({"changes": {}}, True, None),
        ({"changes": {"title": {"old": "A", "new": "B"}}}, False, None),
        ({"changes": {"title": {"old": "", "new": None}}}, True, {}),
    ],
    ids=["U022-BB-12", "U022-BB-13", "U022-BB-14", "U022-BB-15"],
)
def test_resolve_log_changes_empty_or_skipped(data, has_obj, expected):
    sub = SubmissionFactory() if has_obj else None
    log = ActivityLog(content_object=sub, data=data)
    assert resolve_log_changes(log) == expected


@pytest.mark.django_db
@pytest.mark.xfail(reason="NGHI LỖI: pk không phải số không được xử lý", strict=True)
def test_U022_BB_16():
    sub = SubmissionFactory()
    log = ActivityLog(event=sub.event, content_object=sub, data={"changes": {"question-abc": {"old": "a", "new": "b"}}})
    res = resolve_log_changes(log)
    assert "label" not in res["question-abc"]
