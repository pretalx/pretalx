# V2-227 (VerifyView.get_success_url) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.cfp.views import auth as auth_views
from pretalx.cfp.views.auth import VerifyView

pytestmark = pytest.mark.unit


def test_v2_227_c2_branch_l49_true_uses_session_next(monkeypatch):
    """Nhánh L49->L50 (Đúng): request.user == user với verification_next trong session."""
    monkeypatch.setattr(
        auth_views, "reverse", lambda name, kwargs: f"/{kwargs['event']}/me/submissions/"
    )
    user = SimpleNamespace(pk=1)
    session = {"verification_next": "/ev/next/"}
    view = SimpleNamespace(
        request=SimpleNamespace(
            user=user, event=SimpleNamespace(slug="ev"), session=session
        )
    )

    assert VerifyView.get_success_url(view, user) == "/ev/next/"
    assert "verification_next" not in session


def test_v2_227_c2_branch_l49_true_falls_back_to_target(monkeypatch):
    """Nhánh L49->L50 (Đúng): request.user == user nhưng không có verification_next -> target."""
    monkeypatch.setattr(
        auth_views, "reverse", lambda name, kwargs: f"/{kwargs['event']}/me/submissions/"
    )
    user = SimpleNamespace(pk=1)
    view = SimpleNamespace(
        request=SimpleNamespace(
            user=user, event=SimpleNamespace(slug="ev"), session={}
        )
    )

    assert VerifyView.get_success_url(view, user) == "/ev/me/submissions/"


def test_v2_227_c2_branch_l49_false_login_redirect(monkeypatch):
    """Nhánh L49->L51 (Sai): request.user != user -> build_login_redirect_url."""
    monkeypatch.setattr(
        auth_views, "reverse", lambda name, kwargs: f"/{kwargs['event']}/me/submissions/"
    )
    monkeypatch.setattr(
        auth_views,
        "build_login_redirect_url",
        lambda event, target: f"/{event.slug}/login/?next={target}",
    )
    view = SimpleNamespace(
        request=SimpleNamespace(
            user=SimpleNamespace(pk=1),
            event=SimpleNamespace(slug="ev"),
            session={},
        )
    )

    assert (
        VerifyView.get_success_url(view, SimpleNamespace(pk=2))
        == "/ev/login/?next=/ev/me/submissions/"
    )
