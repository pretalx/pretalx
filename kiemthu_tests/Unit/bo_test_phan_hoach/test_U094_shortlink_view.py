# U094 (shortlink_view) — Bộ test Phân hoạch
import pytest
from django.http import Http404
from pretalx.common.views.shortlink import shortlink_view
from pretalx.person.models import SpeakerProfile, User
from pretalx.submission.models import Submission
from tests.factories import EventFactory, SpeakerFactory, SubmissionFactory, UserFactory
from tests.utils import make_orga_user, make_published_schedule, make_request


def _set_code(obj, code):
    type(obj).objects.filter(pk=obj.pk).update(code=code)
    obj.code = code
    return obj

def _admin():
    return UserFactory(is_administrator=True)

def _call(user, code="ABCDE"):
    return shortlink_view(make_request(None, user=user, path=f"/redirect/{code}"), code)


@pytest.mark.django_db
def test_U094_BB_01():
    event = EventFactory(slug="democon")
    sub = _set_code(SubmissionFactory(event=event), "ABCDE")
    resp = _call(make_orga_user(event))
    assert resp.status_code == 302
    assert resp.url == sub.orga_urls.base == "/orga/event/democon/submissions/ABCDE/"


@pytest.mark.django_db
def test_U094_BB_02():
    event = EventFactory(slug="democon")
    sub = _set_code(make_published_schedule(event, 1)[0], "ABCDE")
    resp = _call(None)
    assert resp.status_code == 302
    assert resp.url == sub.urls.public == "/democon/talk/ABCDE/"


@pytest.mark.django_db
def test_U094_BB_03():
    event_a, event_b = EventFactory(), EventFactory()
    _set_code(SubmissionFactory(event=event_b), "ABCDE")
    speaker = _set_code(SpeakerFactory(event=event_a), "ABCDE")
    resp = _call(make_orga_user(event_a))
    assert resp.url == speaker.orga_urls.base


@pytest.mark.django_db
def test_U094_BB_04():
    _set_code(SubmissionFactory(), "ABCDE")
    speaker = _set_code(SpeakerFactory(), "ABCDE")
    resp = _call(speaker.user)
    assert resp.url == speaker.event.urls.user


@pytest.mark.django_db
def test_U094_BB_05():
    event_a, event_b = EventFactory(), EventFactory()
    _set_code(SubmissionFactory(event=event_b), "ABCDE")
    public_sub = make_published_schedule(event_a, 1)[0]
    speaker = _set_code(public_sub.speakers.select_related("event", "user").first(), "ABCDE")
    resp = _call(None)
    assert resp.url == speaker.urls.public


@pytest.mark.django_db
def test_U094_BB_06():
    speaker = _set_code(SpeakerFactory(), "SPK1")
    assert not Submission.objects.filter(code="SPK1").exists()
    resp = _call(_admin(), "SPK1")
    assert resp.url == speaker.user.orga_urls.admin


@pytest.mark.django_db
def test_U094_BB_07():
    _set_code(SubmissionFactory(), "ABCDE")
    _set_code(SpeakerFactory(user=None), "ABCDE")
    assert not User.objects.filter(code="ABCDE").exists()
    with pytest.raises(Http404):
        _call(None)


@pytest.mark.django_db
def test_U094_BB_08():
    _set_code(SubmissionFactory(), "ABCDE")
    _set_code(SpeakerFactory(), "ABCDE")
    _set_code(UserFactory(), "ABCDE")
    with pytest.raises(Http404):
        _call(UserFactory())


@pytest.mark.django_db
def test_U094_BB_09():
    user = _set_code(UserFactory(), "USR1")
    assert not SpeakerProfile.objects.filter(code="USR1").exists()
    resp = _call(_admin(), "USR1")
    assert resp.url == user.orga_urls.admin
