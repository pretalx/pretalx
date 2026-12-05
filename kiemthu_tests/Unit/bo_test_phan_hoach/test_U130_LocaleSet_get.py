# U130 (LocaleSet.get) — Bộ test Phân hoạch
import pytest
from django.conf import settings
from pretalx.cfp.views.locale import LocaleSet
from pretalx.person.models import SpeakerProfile
from tests.factories import EventFactory, SpeakerFactory, UserFactory
from tests.utils import make_request


def _locale(event, user, query):
    request = make_request(event, user=user, path="/locale/set" + query)
    return LocaleSet.as_view()(request)

def _cookie(resp):
    return resp.cookies.get(settings.LANGUAGE_COOKIE_NAME)


@pytest.mark.django_db
def test_U130_BB_01():
    profile = SpeakerFactory()
    user = profile.user
    resp = _locale(profile.event, user, "?locale=de&next=/event/")
    assert resp.url == "/event/"
    profile.refresh_from_db()
    user.refresh_from_db()
    assert (user.locale, profile.locale) == ("de", "de")
    assert _cookie(resp).value == "de"


@pytest.mark.django_db
def test_U130_BB_02():
    resp = _locale(EventFactory(), None, "?locale=de")
    assert resp.url == "/"
    cookie = _cookie(resp)
    assert cookie.value == "de"
    assert cookie["max-age"] == 315360000
    assert cookie["domain"] == (settings.SESSION_COOKIE_DOMAIN or "")


@pytest.mark.django_db
def test_U130_BB_03():
    event, user = EventFactory(), UserFactory()
    resp = _locale(event, user, "?locale=de")
    assert resp.url == "/"
    user.refresh_from_db()
    assert user.locale == "de"
    assert not SpeakerProfile.objects.filter(user=user, event=event).exists()
    assert _cookie(resp).value == "de"


@pytest.mark.django_db
def test_U130_BB_04(mocker):
    user = UserFactory()
    spy = mocker.spy(type(user), "get_speaker")
    resp = _locale(None, user, "?locale=fr&next=/orga/")
    assert resp.url == "/orga/"
    user.refresh_from_db()
    assert user.locale == "fr"
    spy.assert_not_called()
    assert _cookie(resp).value == "fr"


@pytest.mark.django_db
def test_U130_BB_05():
    resp = _locale(EventFactory(), None, "?locale=xx")
    assert (resp.status_code, resp.url) == (302, "/")
    assert _cookie(resp) is None
