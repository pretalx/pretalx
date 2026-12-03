import smtplib
from types import SimpleNamespace

import pytest
from django.test import RequestFactory
from django.urls import reverse

from pretalx.orga.views import admin as admin_views

pytestmark = pytest.mark.unit


def _setup_test_mail(monkeypatch, settings, admins, apply_side_effect=None):
    recorded = {"error": [], "success": [], "apply": []}
    settings.ADMINS = admins

    monkeypatch.setattr(
        admin_views.messages,
        "error",
        lambda request, msg: recorded["error"].append(str(msg)),
    )
    monkeypatch.setattr(
        admin_views.messages,
        "success",
        lambda request, msg: recorded["success"].append(str(msg)),
    )

    def fake_apply(*, kwargs):
        recorded["apply"].append(kwargs)
        if apply_side_effect is not None:
            raise apply_side_effect

    monkeypatch.setattr(
        admin_views.task_send_transient,
        "apply",
        fake_apply,
    )
    return recorded


def test_test_mail_view_post_without_admins_shows_error(monkeypatch, settings):
    recorded = _setup_test_mail(monkeypatch, settings, admins=[])
    request = RequestFactory().post("/orga/admin/test_mail/")

    response = admin_views.TestMailView().post(request)

    assert response.status_code == 302
    assert response.url == reverse("orga:admin.dashboard")
    assert len(recorded["error"]) == 1
    assert "No administrator email addresses" in recorded["error"][0]
    assert recorded["apply"] == []


def test_test_mail_view_post_sends_email_and_reports_success(monkeypatch, settings):
    recorded = _setup_test_mail(
        monkeypatch, settings, admins=["one@example.com", "two@example.com"]
    )
    request = RequestFactory().post("/orga/admin/test_mail/")

    response = admin_views.TestMailView().post(request)

    assert response.status_code == 302
    assert response.url == reverse("orga:admin.dashboard")
    assert len(recorded["apply"]) == 1
    assert recorded["apply"][0]["to"] == ["one@example.com", "two@example.com"]
    assert recorded["apply"][0]["html"] is None
    assert len(recorded["success"]) == 1
    assert "one@example.com, two@example.com" in recorded["success"][0]
    assert recorded["error"] == []


@pytest.mark.parametrize(
    "exc",
    (OSError("network down"), smtplib.SMTPException("smtp error")),
)
def test_test_mail_view_post_logs_error_when_send_fails(
    monkeypatch, settings, exc
):
    recorded = _setup_test_mail(
        monkeypatch, settings, admins=["admin@example.com"], apply_side_effect=exc
    )
    request = RequestFactory().post("/orga/admin/test_mail/")

    response = admin_views.TestMailView().post(request)

    assert response.status_code == 302
    assert response.url == reverse("orga:admin.dashboard")
    assert recorded["success"] == []
    assert len(recorded["error"]) == 1
    assert str(exc) in recorded["error"][0]
