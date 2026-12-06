"""V2-047 (EventAuth.post) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): khóa phiên từ biểu mẫu (request.POST["session"]), dữ liệu phiên cha (parentdata trong SessionStore), đích chuyển hướng (request.POST["target"])
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from django.core.exceptions import PermissionDenied, SuspiciousOperation

from pretalx.cfp.views import auth as auth_module

from pretalx.cfp.views.auth import EventAuth

pytestmark = pytest.mark.unit

def _make_request(post_data, event_pk=7):
    event = SimpleNamespace(
        pk=event_pk,
        urls=SimpleNamespace(base="/ev/", schedule="/ev/schedule/"),
        cfp=SimpleNamespace(urls=SimpleNamespace(public="/ev/cfp/")),
        wip_schedule=SimpleNamespace(urls=SimpleNamespace(public="/ev/wip/")),
    )
    return SimpleNamespace(POST=post_data, event=event, session={})

def _patch_sessions(monkeypatch, mapping):
    class _FakeSessionStore:
        def __init__(self, key):
            self._key = key

        def load(self):
            val = mapping[self._key]
            if isinstance(val, Exception):
                raise val
            return val

    monkeypatch.setattr(auth_module, "SessionStore", _FakeSessionStore)

def _valid_mapping():
    return {
        "s_ok": {"pretalx_event_access_7": "p_ok"},
        "p_ok": {"child_session_7": True},
        "s_bad": SuspiciousOperation("bad"),
        "s_bad_parent": {"pretalx_event_access_7": "p_bad"},
        "p_bad": KeyError("missing"),
        "s_no_child": {"pretalx_event_access_7": "p_empty"},
        "p_empty": {},
    }

def test_V2_047_BB_01_valid_no_target(monkeypatch):
    _patch_sessions(monkeypatch, _valid_mapping())
    req = _make_request({"session": "s_ok"})
    resp = EventAuth.post(req)
    assert req.session["pretalx_event_access_7"] == "p_ok"
    assert resp.status_code == 302
    assert resp.url == "/ev/"

def test_V2_047_BB_02_target_cfp(monkeypatch):
    _patch_sessions(monkeypatch, _valid_mapping())
    req = _make_request({"session": "s_ok", "target": "cfp"})
    resp = EventAuth.post(req)
    assert resp.status_code == 302
    assert resp.url == "/ev/cfp/"

def test_V2_047_BB_03_target_schedule(monkeypatch):
    _patch_sessions(monkeypatch, _valid_mapping())
    req = _make_request({"session": "s_ok", "target": "schedule"})
    resp = EventAuth.post(req)
    assert resp.status_code == 302
    assert resp.url == "/ev/schedule/"

def test_V2_047_BB_04_target_wip_schedule(monkeypatch):
    _patch_sessions(monkeypatch, _valid_mapping())
    req = _make_request({"session": "s_ok", "target": "wip_schedule"})
    resp = EventAuth.post(req)
    assert resp.status_code == 302
    assert resp.url == "/ev/wip/"

def test_V2_047_BB_05_target_unknown_falls_back_to_base(monkeypatch):
    _patch_sessions(monkeypatch, _valid_mapping())
    req = _make_request({"session": "s_ok", "target": "other"})
    resp = EventAuth.post(req)
    assert resp.status_code == 302
    assert resp.url == "/ev/"

def test_V2_047_BB_06_store_load_error(monkeypatch):
    _patch_sessions(monkeypatch, _valid_mapping())
    req = _make_request({"session": "s_bad"})
    with pytest.raises(PermissionDenied):
        EventAuth.post(req)

def test_V2_047_BB_07_parent_store_load_error(monkeypatch):
    _patch_sessions(monkeypatch, _valid_mapping())
    req = _make_request({"session": "s_bad_parent"})
    with pytest.raises(PermissionDenied):
        EventAuth.post(req)

def test_V2_047_BB_08_missing_child_session_key(monkeypatch):
    _patch_sessions(monkeypatch, _valid_mapping())
    req = _make_request({"session": "s_no_child"})
    with pytest.raises(PermissionDenied):
        EventAuth.post(req)
