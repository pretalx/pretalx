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


@pytest.mark.parametrize(
    "forms, expected",
    [
        ([_make_form({"a": "p"}, ("b",))], ["p.a", "settings.b"]),
        ([_make_form()], []),
        ([], []),
        ([_make_form({"heading_font": "display_settings"})], ["display_settings.heading_font"]),
        (
            [_make_form({"a": "p"}, ("b",)), _make_form(hierarkey_fields=("c",))],
            ["p.a", "settings.b", "settings.c"],
        ),
    ],
    ids=["U231-BB-01", "U231-BB-02", "U231-BB-04", "U231-BB-05", "U231-BB-06"],
)
def test_settings_keys(forms, expected):
    assert settings_keys(*forms) == expected


def test_U231_BB_03():
    with pytest.raises(AttributeError):
        settings_keys(object)


@pytest.mark.django_db
def test_U116_BB_01():
    event = EventFactory(display_settings={"heading_font": "Foo", "text_font": ""})
    event.settings.mail_from = "a@b.org"
    form = _make_form({"heading_font": "display_settings"}, ("mail_from",))
    data = settings_snapshot(event, form)
    assert data["display_settings.heading_font"] == "Foo"
    assert "heading_font" not in data["display_settings"]
    assert "text_font" in data["display_settings"]
    assert data["settings.mail_from"] == "a@b.org"


@pytest.mark.django_db
def test_U116_BB_02():
    event = EventFactory(display_settings={}, locales=["en"])
    event.settings.review_help_text = LazyI18nString({"en": "Hi", "de": "Hallo"})
    form = _make_form({"heading_font": "display_settings"}, ("review_help_text",))
    data = settings_snapshot(event, form)
    default_val = Event._meta.get_field("display_settings").default().get("heading_font")
    assert data["display_settings.heading_font"] == default_val
    # SAI_BANG: chỉ LazyGettextProxy mới bị lọc theo locale; dict lưu sẵn giữ nguyên
    assert data["settings.review_help_text"] == {"en": "Hi", "de": "Hallo"}


@pytest.mark.django_db
def test_U116_BB_03(mocker, tmp_path):
    event = EventFactory()
    mocker.patch.object(event, "get_instance_data", return_value={"display_settings": None})
    mocker.patch.object(
        Event, "settings", new_callable=mocker.PropertyMock,
        return_value=SimpleNamespace(some_file=File(ContentFile(b"x"), name="x/y.pdf")),
    )
    form = _make_form({"heading_font": "display_settings"}, ("some_file",))
    data = settings_snapshot(event, form)
    default_val = Event._meta.get_field("display_settings").default().get("heading_font")
    assert data["display_settings.heading_font"] == default_val
    assert data["display_settings"] == {}
    assert data["settings.some_file"] == "x/y.pdf"


@pytest.mark.django_db
def test_U116_BB_04(mocker):
    event = EventFactory()
    raw = {"name": {"en": "E"}, "display_settings": {"heading_font": "Foo"}}
    mocker.patch.object(event, "get_instance_data", return_value=raw)
    assert settings_snapshot(event) == raw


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


@pytest.mark.django_db
def test_U045_BB_01():
    sub = SubmissionFactory(state="submitted", title="A <b>")
    assert activitylog_object_parts(ActivityLog(content_object=sub)) == ("Proposal", sub.orga_urls.base, "A &lt;b&gt;")


@pytest.mark.django_db
def test_U045_BB_02():
    sub = SubmissionFactory(state="accepted", title="A")
    assert activitylog_object_parts(ActivityLog(content_object=sub))[0] == "Session"


@pytest.mark.django_db
def test_U045_BB_03():
    sub = SubmissionFactory(state="confirmed", title="A <x>")
    comment = SubmissionCommentFactory(pk=7, submission=sub)
    text, url, link_text = activitylog_object_parts(ActivityLog(content_object=comment))
    assert text == "Session"
    assert url == sub.orga_urls.comments + "#comment-7"
    assert link_text == escape(sub.title)


@pytest.mark.django_db
def test_U045_BB_04():
    sub = SubmissionFactory(state="submitted")
    review = ReviewFactory(submission=sub)
    text, url, _ = activitylog_object_parts(ActivityLog(content_object=review))
    assert text == "Proposal"
    assert url == sub.orga_urls.reviews


@pytest.mark.django_db
def test_U045_BB_05():
    q = QuestionFactory(question="Bio")
    assert activitylog_object_parts(ActivityLog(content_object=q)) == ("Custom field", q.urls.base, "Bio")


@pytest.mark.django_db
def test_U045_BB_06():
    q = QuestionFactory(question="Size")
    opt = AnswerOptionFactory(question=q)
    assert activitylog_object_parts(ActivityLog(content_object=opt)) == ("Custom field", q.urls.base, "Size")


@pytest.mark.django_db
def test_U045_BB_07():
    sub = SubmissionFactory()
    q = QuestionFactory(event=sub.event, question="Size")
    ans = AnswerFactory(question=q, submission=sub)
    assert activitylog_object_parts(ActivityLog(content_object=ans)) == ("Response to custom field", sub.orga_urls.base, "Size")


@pytest.mark.django_db
def test_U045_BB_08():
    q = QuestionFactory(question="Size")
    ans = AnswerFactory(question=q, submission=None)
    assert activitylog_object_parts(ActivityLog(content_object=ans))[1] == q.urls.base


@pytest.mark.django_db
def test_U045_BB_09():
    event = EventFactory()
    assert activitylog_object_parts(ActivityLog(content_object=event.cfp)) == ("", event.cfp.urls.text, "Call for Proposals")


@pytest.mark.django_db
def test_U045_BB_10():
    tpl = MailTemplateFactory(subject="Welcome")
    assert activitylog_object_parts(ActivityLog(content_object=tpl)) == ("Email template", tpl.urls.base, "Welcome")


@pytest.mark.django_db
def test_U045_BB_11():
    mail = QueuedMailFactory(subject="")
    assert activitylog_object_parts(ActivityLog(content_object=mail)) == ("Email", mail.urls.base, mail.urls.base)


@pytest.mark.django_db
def test_U045_BB_12():
    profile = SpeakerProfile.objects.create(user=UserFactory(), event=EventFactory(), name="Jane")
    assert activitylog_object_parts(ActivityLog(content_object=profile)) == ("Speaker", profile.orga_urls.base, "Jane")


@pytest.mark.django_db
def test_U045_BB_13():
    event = EventFactory(name="DemoCon")
    assert activitylog_object_parts(ActivityLog(content_object=event)) == ("Event", event.orga_urls.base, "DemoCon")


@pytest.mark.django_db
def test_U045_BB_14():
    room = RoomFactory(name="Hall A")
    assert activitylog_object_parts(ActivityLog(content_object=room)) == ("", str(room.urls.base), "Hall A")


@pytest.mark.django_db
def test_U045_BB_15():
    assert activitylog_object_parts(ActivityLog(content_object=None)) == ("", "", "")
