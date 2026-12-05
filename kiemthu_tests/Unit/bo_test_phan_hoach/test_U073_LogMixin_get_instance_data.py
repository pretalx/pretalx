# U073 (LogMixin.get_instance_data) — Bộ test Phân hoạch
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
