"""V2-227 (VerifyView.get_success_url) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `user` so với `self.request.user`, `self.request.session["verification_next"]` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-227 (VerifyView.get_success_url) — Bộ test Hộp đen (Phân hoạch)
from types import SimpleNamespace

import pytest

from pretalx.cfp.views import auth as auth_views
from pretalx.cfp.views.auth import VerifyView

pytestmark = pytest.mark.unit


def test_v2_227_bb_01_same_user_with_verification_next_pops_and_returns(monkeypatch):
    monkeypatch.setattr(
        auth_views,
        "reverse",
        lambda name, kwargs: f"/{kwargs['event']}/me/submissions/",
    )
    user = SimpleNamespace(pk=1)
    session = {"verification_next": "/demo/submit/"}
    view = SimpleNamespace(
        request=SimpleNamespace(
            user=user,
            event=SimpleNamespace(slug="demo"),
            session=session,
        )
    )

    result = VerifyView.get_success_url(view, user)

    assert result == "/demo/submit/"
    assert "verification_next" not in session


def test_v2_227_bb_02_same_user_without_verification_next_returns_target(monkeypatch):
    monkeypatch.setattr(
        auth_views,
        "reverse",
        lambda name, kwargs: f"/{kwargs['event']}/me/submissions/",
    )
    user = SimpleNamespace(pk=1)
    view = SimpleNamespace(
        request=SimpleNamespace(
            user=user,
            event=SimpleNamespace(slug="demo"),
            session={},
        )
    )

    result = VerifyView.get_success_url(view, user)

    assert result == "/demo/me/submissions/"


def test_v2_227_bb_03_different_user_returns_login_redirect(monkeypatch):
    monkeypatch.setattr(
        auth_views,
        "reverse",
        lambda name, kwargs: f"/{kwargs['event']}/me/submissions/",
    )
    monkeypatch.setattr(
        auth_views,
        "build_login_redirect_url",
        lambda event, target: f"/{event.slug}/login/?next={target}",
    )
    u1 = SimpleNamespace(pk=1)
    u2 = SimpleNamespace(pk=2)
    session = {"verification_next": "/demo/submit/"}
    view = SimpleNamespace(
        request=SimpleNamespace(
            user=u1,
            event=SimpleNamespace(slug="demo"),
            session=session,
        )
    )

    result = VerifyView.get_success_url(view, u2)

    assert result == "/demo/login/?next=/demo/me/submissions/"
    assert session["verification_next"] == "/demo/submit/"
