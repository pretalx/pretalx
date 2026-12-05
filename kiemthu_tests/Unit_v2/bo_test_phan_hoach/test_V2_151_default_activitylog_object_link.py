"""V2-151 (default_activitylog_object_link) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `activitylog.content_object`, `(text, url, link_text)` từ `activitylog_object_parts` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-151 (default_activitylog_object_link) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from pretalx.common import log as log_mod

pytestmark = pytest.mark.unit


def test_V2_151_BB_01_no_content_object():
    al = SimpleNamespace(content_object=None)
    assert log_mod.default_activitylog_object_link(None, al) is None


def test_V2_151_BB_02_text_and_url(monkeypatch):
    monkeypatch.setattr(
        log_mod, "activitylog_object_parts", lambda _: ("Proposal", "/orga/sub/1", "My Talk")
    )
    al = SimpleNamespace(content_object=object())
    assert (
        log_mod.default_activitylog_object_link(None, al)
        == 'Proposal <a href="/orga/sub/1">My Talk</a>'
    )


def test_V2_151_BB_03_empty_text_with_url(monkeypatch):
    monkeypatch.setattr(
        log_mod, "activitylog_object_parts", lambda _: ("", "/orga/u/1", "Alice")
    )
    al = SimpleNamespace(content_object=object())
    assert log_mod.default_activitylog_object_link(None, al) == '<a href="/orga/u/1">Alice</a>'


def test_V2_151_BB_04_no_url_with_text_and_link_text(monkeypatch):
    monkeypatch.setattr(
        log_mod, "activitylog_object_parts", lambda _: ("Room", "", "Hall A")
    )
    al = SimpleNamespace(content_object=object())
    assert log_mod.default_activitylog_object_link(None, al) == "Room Hall A"


def test_V2_151_BB_05_blank_parts_returns_none(monkeypatch):
    monkeypatch.setattr(
        log_mod, "activitylog_object_parts", lambda _: ("", "", "   ")
    )
    al = SimpleNamespace(content_object=object())
    assert log_mod.default_activitylog_object_link(None, al) is None
