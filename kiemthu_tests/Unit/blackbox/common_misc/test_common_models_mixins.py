from types import SimpleNamespace
from uuid import UUID

import pytest
from django.db import models
from i18nfield.strings import LazyI18nString

from pretalx.common.models import ActivityLog
from pretalx.common.models.mixins import LogMixin, drop_sensitive_keys
from pretalx.person.models import ProfilePicture
from pretalx.submission.models import Submission
from tests.factories import (
    AnswerOptionFactory,
    EventFactory,
    QuestionFactory,
    ReviewFactory,
    SubmissionFactory,
    TrackFactory,
    UserFactory,
)


@pytest.mark.parametrize(
    "data, expected",
    [
        ({"title": 4, "mail": {"host": "h"}}, {"title": 4, "mail": {"host": "h"}}),
        ({"smtp_password_hint": 1, "client_secret": 2, "api_key": 3, "password": "x"}, {}),
        ("plain", "plain"),
        ({"name": "A", "password": "x"}, {"name": "A"}),
        ({"mail": {"password": "x", "host": "h"}}, {"mail": {"host": "h"}}),
        ({"a": {"b": {"secret": 1, "c": 2}}}, {"a": {"b": {"c": 2}}}),
    ],
    ids=["U232-BB-01", "U232-BB-02", "U232-BB-03", "U232-BB-05", "U232-BB-06", "U232-BB-07"],
)
def test_drop_sensitive_keys(data, expected):
    assert drop_sensitive_keys(data) == expected
    if data == "plain":
        assert drop_sensitive_keys(None) is None


@pytest.mark.xfail(reason="NGHI LỖI: không đệ quy vào list", strict=True)
def test_U232_BB_04():
    assert drop_sensitive_keys({"items": [{"password": "x"}]}) == {"items": [{}]}


@pytest.mark.django_db
def test_U032_BB_01():
    sub = SubmissionFactory()
    log = sub.log_action(".update")
    assert log.action_type == "pretalx.submission.update"
    assert log.content_object == sub
    assert log.person is None
    assert log.data is None
    assert log.is_orga_action is False


@pytest.mark.django_db
def test_U032_BB_02():
    sub = SubmissionFactory()
    user = UserFactory()
    log = sub.log_action(
        "pretalx.submission.update",
        data={"note": "x"},
        old_data={"title": "A"},
        new_data={"title": "B"},
        person=user,
        orga=True,
    )
    assert log.action_type == "pretalx.submission.update"
    assert log.person == user
    assert log.is_orga_action is True
    assert log.event_id == sub.event_id
    assert log.data == {"note": "x", "changes": {"title": {"old": "A", "new": "B"}}}


@pytest.mark.django_db
@pytest.mark.xfail(reason="NGHI LỖI: thay đổi đối số đầu vào của caller", strict=True)
def test_U032_BB_03():
    sub = SubmissionFactory()
    review = ReviewFactory(submission=sub)
    d = {"api_key": "abc", "password": ""}
    log = sub.log_action("pretalx.review.create", data=d, content_object=review)
    assert log.content_object == review
    assert log.data == {"api_key": "********", "password": ""}
    assert d == {"api_key": "abc", "password": ""}


@pytest.mark.django_db
def test_U032_BB_04():
    sub = Submission(title="x")
    assert sub.log_action("pretalx.submission.create") is None
    assert ActivityLog.objects.count() == 0


def test_U032_BB_05():
    class Dummy(LogMixin):
        _state = SimpleNamespace(adding=False)
        pk = "abc"

    assert Dummy().log_action("x.y") is None


def test_U032_BB_06():
    class Dummy(LogMixin):
        _state = SimpleNamespace(adding=False)
        pk = 1
        log_prefix = None

    assert Dummy().log_action(".update") is None


@pytest.mark.django_db
def test_U032_BB_07():
    sub = SubmissionFactory()
    with pytest.raises(TypeError, match="Logged data should always be a dictionary, not <class 'list'>."):
        sub.log_action(".update", data=["x"])


@pytest.mark.django_db
def test_U032_BB_08():
    sub = SubmissionFactory()
    assert sub.log_action(".update", old_data={"title": "A"}, new_data={"title": "A"}) is None


@pytest.mark.django_db
def test_U032_BB_09():
    sub = SubmissionFactory()
    log = sub.log_action(".update", data={"note": "x"}, old_data={"t": "A"}, new_data={"t": "A"})
    assert log.data == {"note": "x"}


@pytest.mark.django_db
def test_U032_BB_10():
    sub = SubmissionFactory()
    log = sub.log_action(".update", old_data={"title": "A"}, new_data={"title": "B"})
    assert log.data == {"changes": {"title": {"old": "A", "new": "B"}}}


@pytest.mark.django_db
def test_U073_BB_01():
    sub = SubmissionFactory()
    track = TrackFactory(pk=3, event=sub.event)
    sub.track_id = track.pk
    assert sub.get_instance_data()["track"] == 3


@pytest.mark.django_db
def test_U073_BB_02():
    event = EventFactory(logo="event/logo.webp")
    assert event.get_instance_data()["logo"] == "event/logo.webp"


@pytest.mark.django_db
def test_U073_BB_03():
    event = EventFactory(logo=None)
    assert event.get_instance_data()["logo"] is None


def test_U073_BB_04():
    f = models.UUIDField()
    f.name = "uid"
    obj = SimpleNamespace(_meta=SimpleNamespace(fields=[f]), uid=UUID("12345678-1234-5678-1234-567812345678"))
    assert LogMixin.get_instance_data(obj)["uid"] == "12345678-1234-5678-1234-567812345678"
    obj.uid = None
    assert LogMixin.get_instance_data(obj)["uid"] is None


@pytest.mark.django_db
def test_U073_BB_05():
    q = QuestionFactory(question=LazyI18nString({"en": "Size", "de": ""}))
    assert q.get_instance_data()["question"] == {"en": "Size"}


@pytest.mark.django_db
def test_U073_BB_06():
    sub = SubmissionFactory(duration=30, state="submitted")
    data = sub.get_instance_data()
    assert data["duration"] == 30
    assert data["state"] == "submitted"


@pytest.mark.django_db
def test_U073_BB_07():
    sub = SubmissionFactory()
    data = sub.get_instance_data()
    assert not ({"created", "updated", "event", "code"} & data.keys())


@pytest.mark.django_db
def test_U073_BB_08():
    user = UserFactory()
    assert "password" not in user.get_instance_data()


@pytest.mark.django_db
def test_U073_BB_09():
    pic = ProfilePicture.objects.create(user=UserFactory())
    data = LogMixin.get_instance_data(pic)
    assert not any("thumbnail" in k for k in data)


def test_U073_BB_10():
    f1 = models.DateTimeField(auto_now_add=True)
    f1.name = "timestamp"
    f2 = models.DateTimeField(auto_now=True)
    f2.name = "modified"
    obj = SimpleNamespace(_meta=SimpleNamespace(fields=[f1, f2]), timestamp="t", modified="m")
    data = LogMixin.get_instance_data(obj)
    assert "timestamp" not in data and "modified" not in data


@pytest.mark.django_db
def test_U185_BB_01(mocker):
    opt = AnswerOptionFactory()
    spy = mocker.spy(opt.question, "log_action")
    res = opt.delete()
    assert isinstance(res, tuple)
    spy.assert_called_once_with("pretalx.question.option.delete")


@pytest.mark.django_db
def test_U185_BB_02(mocker):
    opt = AnswerOptionFactory()
    user = UserFactory()
    spy = mocker.spy(opt.question, "log_action")
    opt.delete(log_kwargs={"person": user, "orga": True})
    spy.assert_called_once_with("pretalx.question.option.delete", person=user, orga=True)


@pytest.mark.django_db
def test_U185_BB_03(mocker):
    opt = AnswerOptionFactory()
    spy = mocker.spy(opt.question, "log_action")
    opt.delete(skip_log=True)
    spy.assert_not_called()


@pytest.mark.django_db
def test_U185_BB_04():
    sub = SubmissionFactory()
    sub.delete()


@pytest.mark.django_db
def test_U185_BB_05(mocker):
    opt = AnswerOptionFactory()
    mocker.patch.object(type(opt), "log_parent", new_callable=mocker.PropertyMock, return_value=object())
    opt.delete()


@pytest.mark.django_db
def test_U185_BB_06(mocker):
    opt = AnswerOptionFactory()
    spy = mocker.spy(opt.question, "log_action")
    mocker.patch.object(opt, "log_prefix", None)
    opt.delete()
    spy.assert_not_called()
