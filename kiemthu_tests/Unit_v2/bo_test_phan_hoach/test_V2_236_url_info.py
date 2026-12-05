"""V2-236 (url_info) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `request.resolver_match`, `request.user.is_anonymous`, `request.path_info` (khi qua điều kiện `if`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-236 (url_info) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from django.http import Http404

from pretalx.common import context_processors as cp

pytestmark = pytest.mark.unit


def _req(namespaces=None, is_anonymous=False, path_info="/orga/ev/"):
    rm = None if namespaces is None else SimpleNamespace(namespaces=namespaces)
    return SimpleNamespace(
        resolver_match=rm,
        user=SimpleNamespace(is_anonymous=is_anonymous),
        path_info=path_info,
    )


def test_V2_236_BB_01_orga_authenticated_resolved(monkeypatch):
    monkeypatch.setattr(cp, "resolve", lambda path: SimpleNamespace(url_name="event.dashboard"))
    assert cp.url_info(_req(namespaces=["orga"], is_anonymous=False)) == {
        "url_name": "event.dashboard"
    }


def test_V2_236_BB_02_plugins_authenticated_http404(monkeypatch):
    def raise_404(path):
        raise Http404()

    monkeypatch.setattr(cp, "resolve", raise_404)
    assert cp.url_info(_req(namespaces=["plugins"], is_anonymous=False)) == {"url_name": ""}


def test_V2_236_BB_03_non_matching_namespace():
    assert cp.url_info(_req(namespaces=["cfp"], is_anonymous=False)) == {}


def test_V2_236_BB_04_resolver_match_none():
    assert cp.url_info(_req(namespaces=None, is_anonymous=False)) == {}


def test_V2_236_BB_05_anonymous_user():
    assert cp.url_info(_req(namespaces=["orga"], is_anonymous=True)) == {}
