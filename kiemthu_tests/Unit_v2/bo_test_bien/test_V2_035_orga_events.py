"""V2-035 (orga_events) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: request.path, phản hồi signal nav_event (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U035 (orga_events) — Bộ test Biên & Cận biên


from types import SimpleNamespace


import pytest


from django.conf import settings


from django.contrib.auth.models import AnonymousUser


from pretalx.orga import context_processors as cp


from tests.utils import make_request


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


SETTINGS_URL = "/orga/event/demo/settings/mail/"


def _user(*perms):
    return SimpleNamespace(is_authenticated=True, has_perm=lambda p, o=None: p in perms)


@pytest.fixture
def signals(mocker):
    """Mock các signal plugin; trả dict để test tự đặt kết quả send_robust."""
    mocks = {
        name: mocker.patch.object(cp, name)
        for name in ("nav_event", "nav_event_settings", "html_head", "nav_global")
    }
    for mock in mocks.values():
        mock.send_robust.return_value = []
    mocks["nav_event_settings"].send_robust.return_value = [
        (None, [{"url": SETTINGS_URL}])
    ]
    return mocks


@pytest.fixture
def demo(event):
    event.custom_domain = "https://conf.example.org"
    return event


def test_U035_BB_11(signals):
    request = make_request(None, user=_user(), path="/orga/")
    del request.event
    assert cp.orga_events(request) == {"settings": settings, "nav_global": []}


@pytest.mark.django_db
def test_U035_BB_12(event):
    request = make_request(event, user=_user(), path="/orga")
    assert cp.orga_events(request) == {}
