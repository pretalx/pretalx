"""V2-035 (orga_events) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): đường dẫn yêu cầu (request.path), số mục điều hướng từ nav_event
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): người dùng (request.user), sự kiện (request.event), danh sách mục cài đặt (nav_settings), tên miền riêng (event.custom_domain), trạng thái công khai (event.is_public), quyền người dùng trên sự kiện, khóa phiên con (child_session_<pk>)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest
from django.conf import settings
from django.contrib.auth.models import AnonymousUser
from django.test import RequestFactory
from django.utils.crypto import get_random_string

from pretalx.orga import context_processors as cp

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

_rf = RequestFactory()
SETTINGS_URL = "/orga/event/demo/settings/mail/"


class _SimpleSession(dict):
    modified = False

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.session_key = get_random_string(32)


def _make_request(event, user=None, path="/"):
    request = _rf.get(path)
    request.event = event
    request.user = user if user is not None else AnonymousUser()
    request.session = _SimpleSession()
    return request


@pytest.fixture(autouse=True)
def fake_session_store(monkeypatch):
    stores = {}

    class _FakeSessionStore(dict):
        def __init__(self, session_key=None):
            super().__init__()
            self.session_key = session_key
            if session_key and session_key in stores:
                self.update(stores[session_key])

        def exists(self, key):
            return key in stores

        def create(self):
            self.session_key = get_random_string(32)
            stores[self.session_key] = dict(self)

    monkeypatch.setattr(cp, "SessionStore", _FakeSessionStore)
    return _FakeSessionStore


@pytest.fixture
def event():
    return SimpleNamespace(pk=1, name="Demo", custom_domain="", is_public=True)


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


def test_V2_035_BB_01(demo, signals):
    demo.is_public = False
    signals["nav_event"].send_robust.return_value = [(None, ["a", "b"])]
    request = _make_request(demo, user=_user("event.view_event"), path=SETTINGS_URL)
    ctx = cp.orga_events(request)
    key = f"child_session_{demo.pk}"
    store = cp.SessionStore(session_key=ctx["new_session"])
    assert ctx["nav_event"] == ["a", "b"]
    assert ctx["nav_settings_expanded"] is True
    assert "html_head" in ctx
    assert store[f"pretalx_event_access_{demo.pk}"] == request.session.session_key
    assert request.session[key] == ctx["new_session"]
    assert ctx["pagination_sizes"] == [50, 100, 250]


def test_V2_035_BB_02(demo, signals, mocker):
    request = _make_request(
        demo, user=_user("schedule.orga_view_schedule"), path="/orga/event/demo/"
    )
    request.session[f"child_session_{demo.pk}"] = "abc"
    mocker.patch.object(cp.SessionStore, "exists", return_value=True)
    create = mocker.patch.object(cp.SessionStore, "create")
    ctx = cp.orga_events(request)
    assert ctx["nav_settings_expanded"] is False
    assert ctx["new_session"] == "abc"
    create.assert_not_called()
    assert ctx["pagination_sizes"] == [50, 100, 250]


def test_V2_035_BB_03(demo, signals, mocker):
    request = _make_request(
        demo, user=_user("schedule.orga_view_schedule"), path="/orga/event/demo/"
    )
    request.session[f"child_session_{demo.pk}"] = "abc"
    mocker.patch.object(cp.SessionStore, "exists", return_value=False)
    ctx = cp.orga_events(request)
    assert ctx["new_session"] != "abc"
    assert request.session[f"child_session_{demo.pk}"] == ctx["new_session"]


def test_V2_035_BB_04(demo, signals, mocker):
    create = mocker.patch.object(cp.SessionStore, "create")
    request = _make_request(demo, user=_user("event.view_event"), path="/orga/event/demo/")
    ctx = cp.orga_events(request)
    assert "new_session" not in ctx
    create.assert_not_called()
    assert "nav_event" in ctx
    assert "pagination_sizes" in ctx


def test_V2_035_BB_05(event, signals):
    event.custom_domain = ""
    user = _user("event.view_event", "schedule.orga_view_schedule")
    request = _make_request(event, user=user, path="/orga/event/demo/")
    ctx = cp.orga_events(request)
    assert "new_session" not in ctx
    assert f"child_session_{event.pk}" not in request.session
    assert "html_head" in ctx
    assert "pagination_sizes" in ctx


def test_V2_035_BB_06(signals):
    signals["nav_global"].send_robust.return_value = [
        (None, [{"label": "A"}]),
        (None, None),
        (None, []),
    ]
    request = _make_request(None, user=_user(), path="/orga/event/")
    del request.event
    ctx = cp.orga_events(request)
    assert ctx["settings"] is settings
    assert ctx["nav_global"] == [{"label": "A"}]
    assert "nav_event" not in ctx
    assert "pagination_sizes" not in ctx


def test_V2_035_BB_07():
    request = _make_request(None, user=_user(), path="/")
    assert cp.orga_events(request) == {}


def test_V2_035_BB_08():
    request = _make_request(None, path="/orga/")
    del request.user
    assert cp.orga_events(request) == {"settings": settings}


def test_V2_035_BB_09():
    request = _make_request(None, user=AnonymousUser(), path="/orga/")
    assert cp.orga_events(request) == {"settings": settings}


def test_V2_035_BB_10(event, signals):
    signals["nav_event"].send_robust.return_value = [
        (None, None),
        (None, {"x": 1}),
        (None, ValueError("boom")),
    ]
    request = _make_request(event, user=_user(), path="/orga/event/demo/")
    ctx = cp.orga_events(request)
    assert ctx["nav_event"] == []
    assert {"settings", "nav_settings", "html_head", "pagination_sizes"} <= set(ctx)


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


def test_V2_035_BB_11(signals):
    request = _make_request(None, user=_user(), path="/orga/")
    del request.event
    assert cp.orga_events(request) == {"settings": settings, "nav_global": []}


def test_V2_035_BB_12(event):
    request = _make_request(event, user=_user(), path="/orga")
    assert cp.orga_events(request) == {}


def test_V2_035_BB_13(signals):
    request = _make_request(None, user=_user(), path="/orga/a")
    del request.event
    assert cp.orga_events(request) == {"settings": settings, "nav_global": []}


def test_V2_035_BB_14(event, signals):
    signals["nav_event"].send_robust.return_value = [(None, [])]
    request = _make_request(event, user=_user(), path="/orga/event/demo/")
    ctx = cp.orga_events(request)
    assert ctx["nav_event"] == []


def test_V2_035_BB_15(event, signals):
    signals["nav_event"].send_robust.return_value = [(None, ["a"])]
    request = _make_request(event, user=_user(), path="/orga/event/demo/")
    ctx = cp.orga_events(request)
    assert ctx["nav_event"] == ["a"]
