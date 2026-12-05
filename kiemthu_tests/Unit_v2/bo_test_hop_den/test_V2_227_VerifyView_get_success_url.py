"""V2-227 (VerifyView.get_success_url) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): user so với self.request.user, self.request.session["verification_next"]
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
