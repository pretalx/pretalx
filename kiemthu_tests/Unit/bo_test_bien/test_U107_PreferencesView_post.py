# U107 (PreferencesView.post) — Bộ test Biên & Cận biên


import json


import pytest


from django.urls import reverse


from django_scopes import scopes_disabled


from pretalx.api.versions import CURRENT_VERSION


from pretalx.common.models import ActivityLog


from pretalx.common.text.phrases import phrases


from pretalx.orga.views.person import PreferencesView, UserSettings


from pretalx.person.models.auth_token import UserApiToken


from pretalx.person.models.preferences import UserEventPreferences


from tests.factories import UserApiTokenFactory, UserFactory


from tests.utils import make_view, refresh


from django.contrib.messages.storage.fallback import FallbackStorage


from django.test import RequestFactory


from tests.factories import EventFactory


from tests.utils import SimpleSession, make_orga_user


_rf = RequestFactory()


def build_request(event, user, method="get", data=None, body=None, path="/", headers=None):
    """Request kèm session + message storage; body (dict/str) -> gửi dạng JSON thô."""
    kw = {"headers": headers} if headers else {}
    if body is not None:
        raw = body if isinstance(body, str) else json.dumps(body)
        request = getattr(_rf, method)(path, data=raw, content_type="application/json", **kw)
    else:
        request = getattr(_rf, method)(path, data=data or {}, **kw)
    request.event = event
    request.user = user
    request.session = SimpleSession()
    request._messages = FallbackStorage(request)
    return request


def msgs(request):
    names = {10: "debug", 20: "info", 25: "success", 30: "warning", 40: "error"}
    return [(names[m.level], str(m.message)) for m in request._messages._queued_messages]


@pytest.fixture
def event():
    return EventFactory()


@pytest.fixture
def orga(event):
    return make_orga_user(event)


USER_URL = "/orga/me"


def _post(user, data, event=None):
    request = build_request(event, user, method="post", data=data)
    view = make_view(UserSettings, request)
    return request, view.post(request)


def _token(token):
    return UserApiToken.objects.select_related("user").get(pk=token.pk)


def _old_token(user, **kwargs):
    return UserApiTokenFactory(user=user, version="v0", **kwargs)


def _pref_post(event, user, body, initial=None):
    prefs = user.get_event_preferences(event)
    for key, value in (initial or {}).items():
        prefs.set(key, value, commit=False)
    prefs.save()
    request = build_request(event, user, method="post", body=body)
    resp = make_view(PreferencesView, request).post(request)
    return resp, json.loads(resp.content), UserEventPreferences.objects.get(event=event, user=user)


COLS = "tables.submissions.columns"


ORD = "tables.submissions.ordering"


@pytest.mark.django_db
@pytest.mark.parametrize('body, initial, key, expected', [({'ordering': []}, {ORD: ['title']}, ORD, None), ({'columns': []}, {}, COLS, []), ({'ordering': ['title']}, {}, ORD, ['title']), ({'columns': ['title']}, {}, COLS, ['title'])], ids=['U107-BB-11', 'U107-BB-12', 'U107-BB-13', 'U107-BB-14'])
def test_pref_boundaries(event, orga, body, initial, key, expected):
    resp, data, prefs = _pref_post(event, orga, {"table_name": "submissions", **body}, initial)
    assert resp.status_code == 200 and data == {"success": True}
    assert prefs.get(key) == expected
