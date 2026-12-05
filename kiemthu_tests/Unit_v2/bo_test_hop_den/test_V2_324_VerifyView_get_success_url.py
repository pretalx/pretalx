"""V2-324 (VerifyView.get_success_url) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.user == user, session['verification_next']
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt

from urllib.parse import quote

import pytest

from django.contrib.auth.models import AnonymousUser

from django.urls import reverse

from django.utils.timezone import now

from freezegun import freeze_time

from pretalx.common.text.phrases import phrases

from pretalx.orga.views.auth import RecoverView, VerifyView

from tests.factories import UserFactory

from tests.utils import make_request, make_view

from tests.factories import EventFactory, TeamFactory, UserFactory

from tests.utils import make_orga_user

@pytest.fixture
def event():
    return EventFactory(name="Demo")

@pytest.fixture
def orga_user(event):
    return make_orga_user(event)

@pytest.fixture
def make_reviewer(event):
    """Tạo user thuộc một team reviewer của event."""

    def _make(tracks=(), user=None, **team_kwargs):
        team_kwargs.setdefault("can_change_submissions", False)
        team = TeamFactory(
            organiser=event.organiser, all_events=True, is_reviewer=True, **team_kwargs
        )
        user = user or UserFactory()
        team.members.add(user)
        if tracks:
            team.limit_tracks.set(tracks)
        return user

    return _make

MOD = "pretalx.orga.views.auth"

def dispatch(event, token):
    request = make_request(event)
    view = make_view(RecoverView, request, token=token)
    view.user = None
    view.args = ()
    return view, view.dispatch(request, token=token)

def make_user(delta):
    return UserFactory(pw_reset_token="abc", pw_reset_time=now() - delta)

@pytest.mark.django_db
@pytest.mark.parametrize(
    "nxt, expected",
    [("/orga/event/demo/", "/orga/event/demo/"), ("", None)],
    ids=["U288-BB-01", "U288-BB-02"],
)
def test_verify_success_url_same_user(event, nxt, expected):
    u = UserFactory()
    request = make_request(event, user=u)
    request.session["verification_next"] = nxt
    result = make_view(VerifyView, request).get_success_url(u)
    assert result == (expected or reverse("orga:event.list"))
    assert "verification_next" not in request.session

@pytest.mark.django_db
def test_U288_BB_03(event):
    u = UserFactory()
    request = make_request(event, user=AnonymousUser())
    request.session["verification_next"] = "/x/"
    result = make_view(VerifyView, request).get_success_url(u)
    assert result == reverse("orga:login") + "?next=" + quote(reverse("orga:event.list"))
    assert request.session["verification_next"] == "/x/"
