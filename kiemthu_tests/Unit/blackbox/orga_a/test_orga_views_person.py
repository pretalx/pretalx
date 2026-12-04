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

from .conftest import build_request, msgs

USER_URL = "/orga/me"


def _post(user, data, event=None):
    request = build_request(event, user, method="post", data=data)
    view = make_view(UserSettings, request)
    return request, view.post(request)


def _token(token):
    return UserApiToken.objects.select_related("user").get(pk=token.pk)


def _old_token(user, **kwargs):
    return UserApiTokenFactory(user=user, version="v0", **kwargs)


# ---------------------------- UserSettings.post ----------------------------


@pytest.mark.django_db
def test_U054_BB_01():
    user = UserFactory(pending_email="new@x.com")
    request, resp = _post(user, {"form": "cancel_email_change"})
    assert refresh(user).pending_email is None
    assert msgs(request) == [("success", str(phrases.base.email_change_cancelled))]
    assert resp.status_code == 302
    assert resp.url == reverse("orga:user.view") == USER_URL


@pytest.mark.django_db
def test_U054_BB_02():
    user = UserFactory(password="oldpw-Secret1!")
    data = {
        "form": "login",
        "old_password": "oldpw-Secret1!",
        "email": user.email,
        "password": "Brand-New-Pass-77",
        "password_repeat": "Brand-New-Pass-77",
    }
    request, resp = _post(user, data)
    assert refresh(user).check_password("Brand-New-Pass-77")
    assert msgs(request) == [("success", str(phrases.base.saved))]
    assert resp.status_code == 302 and resp.url == USER_URL


@pytest.mark.django_db
def test_U054_BB_03():
    user = UserFactory(email="a@x.com", password="oldpw-Secret1!")
    data = {"form": "login", "old_password": "oldpw-Secret1!", "email": "b@x.com"}
    request, resp = _post(user, data)
    m = msgs(request)
    assert m[0] == ("success", str(phrases.base.saved))
    assert m[1][0] == "info" and "b@x.com" in m[1][1]
    assert resp.status_code == 302 and resp.url == USER_URL


@pytest.mark.django_db
def test_U054_BB_04():
    user = UserFactory()
    request, resp = _post(user, {"form": "profile", "name": "New Name", "locale": "en"})
    assert refresh(user).name == "New Name"
    assert ("success", str(phrases.base.saved)) in msgs(request)
    assert ActivityLog.objects.filter(action_type="pretalx.user.profile.update").exists()
    assert resp.status_code == 302 and resp.url == USER_URL


@pytest.mark.django_db
def test_U054_BB_05(orga):
    data = {"form": "token", "name": "ci", "all_events": "on", "permission_preset": "read"}
    request, resp = _post(orga, data)
    token = UserApiToken.objects.get(user=orga, name="ci")
    level, text = msgs(request)[0]
    assert level == "info" and text.startswith("This is your new API token") and token.token in text
    assert ActivityLog.objects.filter(action_type="pretalx.user.token.create").exists()
    assert resp.status_code == 302 and resp.url == USER_URL


@pytest.mark.django_db
def test_U054_BB_06():
    user = UserFactory()
    data = {"form": "token", "name": "ci", "all_events": "on", "permission_preset": "read"}
    request, resp = _post(user, data)
    assert UserApiToken.objects.filter(user=user).count() == 0
    assert msgs(request) == [("error", str(phrases.base.error_saving_changes))]
    assert resp.status_code == 200 and resp.template_name == ["orga/user.html"]


@pytest.mark.django_db
@pytest.mark.parametrize(
    "data_fn", [lambda t: {"tokenupgrade": t.pk}, lambda t: {"form": "xyz", "tokenupgrade": t.pk}],
    ids=["U054-BB-07", "U054-BB-09"],
)
def test_tokenupgrade(data_fn):
    user = UserFactory()
    token = _old_token(user)
    request, resp = _post(user, data_fn(token))
    with scopes_disabled():
        assert refresh(token).version == CURRENT_VERSION
    assert msgs(request) == [("success", "The API token has been upgraded.")]
    assert resp.status_code == 302 and resp.url == USER_URL


@pytest.mark.django_db
@pytest.mark.parametrize(
    "data_fn", [lambda t: {"revoke": t.pk}, lambda t: {"tokenupgrade": "", "revoke": t.pk}],
    ids=["U054-BB-08", "U054-BB-13"],
)
def test_revoke(data_fn):
    user = UserFactory()
    token = UserApiTokenFactory(user=user)
    request, resp = _post(user, data_fn(token))
    with scopes_disabled():
        assert not _token(token).is_active
    assert msgs(request) == [("success", "The API token was revoked.")]
    assert resp.status_code == 302 and resp.url == USER_URL


@pytest.mark.django_db
def test_U054_BB_10():
    user = UserFactory(password="oldpw-Secret1!")
    request = build_request(None, user, method="post", data={"form": "login", "old_password": "wrong"})
    view = make_view(UserSettings, request)
    resp = view.post(request)
    assert refresh(user).check_password("oldpw-Secret1!")
    assert msgs(request) == [("error", str(phrases.base.error_saving_changes))]
    assert resp.status_code == 200 and resp.template_name == ["orga/user.html"]
    assert view.login_form.errors


@pytest.mark.django_db
def test_U054_BB_11():
    user = UserFactory()
    other_token = _old_token(UserFactory())
    request, resp = _post(user, {"tokenupgrade": other_token.pk})
    with scopes_disabled():
        assert refresh(other_token).version == "v0"
    assert msgs(request) == []
    assert resp.status_code == 302 and resp.url == USER_URL


@pytest.mark.django_db
@pytest.mark.xfail(reason="NGHI LỖI: pk không phải số không được kiểm tra trước khi lọc (ValueError)", strict=True)
def test_U054_BB_12():
    user = UserFactory()
    request, resp = _post(user, {"tokenupgrade": "abc"})
    assert resp.status_code == 302 and resp.url == USER_URL


@pytest.mark.django_db
def test_U054_BB_14():
    user = UserFactory()
    token = UserApiTokenFactory(user=user)
    request, resp = _post(user, {"revoke": 99999})
    with scopes_disabled():
        assert _token(token).is_active
    assert msgs(request) == []
    assert resp.status_code == 302 and resp.url == USER_URL


@pytest.mark.django_db
def test_U054_BB_15():
    user = UserFactory()
    token = UserApiTokenFactory(user=user)
    request, resp = _post(user, {"revoke": ""})
    assert msgs(request) == [("error", str(phrases.base.error_saving_changes))]
    assert resp.status_code == 200 and resp.template_name == ["orga/user.html"]
    with scopes_disabled():
        assert _token(token).is_active


# ---------------------------- PreferencesView.post ----------------------------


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
def test_U107_BB_01(event, orga):
    resp, data, prefs = _pref_post(
        event, orga, {"table_name": "submissions", "reset": True}, {COLS: ["title"], ORD: ["-title"]}
    )
    assert resp.status_code == 200 and data == {"success": True}
    assert prefs.get(COLS) is None and prefs.get(ORD) is None


@pytest.mark.django_db
def test_U107_BB_02(event, orga):
    body = {"table_name": "submissions", "columns": ["title", "state"], "ordering": ["-title"]}
    resp, data, prefs = _pref_post(event, orga, body)
    assert resp.status_code == 200 and data == {"success": True}
    assert prefs.get(COLS) == ["title", "state"] and prefs.get(ORD) == ["-title"]


@pytest.mark.django_db
def test_U107_BB_03(event, orga):
    resp, data, prefs = _pref_post(
        event, orga, {"table_name": "submissions", "ordering": []}, {COLS: ["title"], ORD: ["-title"]}
    )
    assert resp.status_code == 200 and data == {"success": True}
    assert prefs.get(ORD) is None and prefs.get(COLS) == ["title"]


@pytest.mark.django_db
def test_U107_BB_04(event, orga):
    resp, data, prefs = _pref_post(
        event, orga, {"table_name": "submissions", "columns": ["state"]}, {ORD: ["-title"]}
    )
    assert resp.status_code == 200 and data == {"success": True}
    assert prefs.get(COLS) == ["state"] and prefs.get(ORD) == ["-title"]


@pytest.mark.django_db
@pytest.mark.parametrize(
    "body, error",
    [
        ("abc", "Invalid JSON"),
        ({}, "table_name is required"),
        ({"table_name": ""}, "table_name is required"),
        ({"table_name": "submissions", "columns": "title"}, "columns must be a list"),
        ({"table_name": "submissions", "columns": ["title"], "ordering": {"a": 1}}, "ordering must be a list"),
    ],
    ids=["U107-BB-05", "U107-BB-07", "U107-BB-08", "U107-BB-09", "U107-BB-10"],
)
def test_pref_bad_request(event, orga, body, error):
    resp, data, prefs = _pref_post(event, orga, body)
    assert resp.status_code == 400 and data == {"error": error}
    assert prefs.get(COLS) is None and prefs.get(ORD) is None


@pytest.mark.django_db
@pytest.mark.xfail(reason="NGHI LỖI: thiếu kiểm tra kiểu object -> trả 500 thay vì 400", strict=True)
def test_U107_BB_06(event, orga):
    resp, data, prefs = _pref_post(event, orga, "[1]")
    assert resp.status_code == 400


@pytest.mark.django_db
@pytest.mark.parametrize(
    "body, initial, key, expected",
    [
        ({"ordering": []}, {ORD: ["title"]}, ORD, None),
        ({"columns": []}, {}, COLS, []),
        ({"ordering": ["title"]}, {}, ORD, ["title"]),
        ({"columns": ["title"]}, {}, COLS, ["title"]),
    ],
    ids=["U107-BB-11", "U107-BB-12", "U107-BB-13", "U107-BB-14"],
)
def test_pref_boundaries(event, orga, body, initial, key, expected):
    resp, data, prefs = _pref_post(event, orga, {"table_name": "submissions", **body}, initial)
    assert resp.status_code == 200 and data == {"success": True}
    assert prefs.get(key) == expected
