# V2-151 (default_activitylog_object_link) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common import log as log_mod

pytestmark = pytest.mark.unit


def test_c2_no_content_object():
    # L637->L638 (Đúng)
    assert log_mod.default_activitylog_object_link(None, SimpleNamespace(content_object=None)) is None


def test_c2_content_object_with_url_and_without_url(monkeypatch):
    # L637->L639 (Sai), L641->L642 (Đúng) - cả nhánh url truthy và url falsy
    al = SimpleNamespace(content_object=object())

    monkeypatch.setattr(log_mod, "activitylog_object_parts", lambda _: ("Session", "/s/1", "Title"))
    assert log_mod.default_activitylog_object_link(None, al) == 'Session <a href="/s/1">Title</a>'

    monkeypatch.setattr(log_mod, "activitylog_object_parts", lambda _: ("", "", "Plain"))
    assert log_mod.default_activitylog_object_link(None, al) == "Plain"


def test_c2_content_object_empty_text_and_whitespace_link(monkeypatch):
    # L637->L639 (Sai), L641->thoát hàm (Sai)
    al = SimpleNamespace(content_object=object())
    monkeypatch.setattr(log_mod, "activitylog_object_parts", lambda _: ("", None, "  \t "))
    assert log_mod.default_activitylog_object_link(None, al) is None
