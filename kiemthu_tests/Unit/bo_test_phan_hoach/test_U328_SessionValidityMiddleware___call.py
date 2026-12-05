# U328 (SessionValidityMiddleware.__call__) — Bộ test Phân hoạch
import pytest
from django.core.exceptions import BadRequest
from django.http import HttpResponse
from django.test import RequestFactory
from django.urls import reverse
from pretalx.common.middleware.security import (
    RejectInvalidInputMiddleware,
    SessionValidityMiddleware,
)
from pretalx.common.security import SessionInvalidError, SessionReauthRequiredError
from tests.factories import EventFactory, UserFactory
from tests.utils import make_request


_rf = RequestFactory()


@pytest.mark.django_db
def test_U328_BB_01(mocker):
    user = UserFactory()
    req = make_request(None, user=user, path="/orga/event/", is_orga_url=True)
    mocker.patch("pretalx.common.middleware.security.assert_session_valid")
    get_resp = mocker.Mock(return_value=HttpResponse(status=200))
    resp = SessionValidityMiddleware(get_resp)(req)
    get_resp.assert_called_once_with(req)
    assert resp.status_code == 200


@pytest.mark.django_db
def test_U328_BB_02(mocker):
    user = UserFactory()
    req = make_request(None, user=user, path="/orga/event/", is_orga_url=True)
    mocker.patch(
        "pretalx.common.middleware.security.assert_session_valid",
        side_effect=SessionInvalidError(),
    )
    mock_logout = mocker.patch("pretalx.common.middleware.security.logout")
    get_resp = mocker.Mock()
    resp = SessionValidityMiddleware(get_resp)(req)
    mock_logout.assert_called_once_with(req)
    get_resp.assert_not_called()
    assert resp.status_code == 302
    assert "next=/orga/event/" in resp["Location"] or "next=%2Forga%2Fevent%2F" in resp["Location"]


@pytest.mark.django_db
def test_U328_BB_03(mocker):
    user = UserFactory()
    req = make_request(None, user=user, path="/orga/event/", is_orga_url=True)
    mocker.patch(
        "pretalx.common.middleware.security.assert_session_valid",
        side_effect=SessionReauthRequiredError(),
    )
    get_resp = mocker.Mock()
    resp = SessionValidityMiddleware(get_resp)(req)
    get_resp.assert_not_called()
    assert resp.status_code == 302
    assert resp["Location"] == f"{reverse('orga:user.reauth')}?next=/orga/event/"
