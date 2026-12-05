"""V2-216 (PretalxViewSetMixin.get_serializer_context) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.event`, `self.request.GET["lang"]`, `self.api_version` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-216 (PretalxViewSetMixin.get_serializer_context) — Bộ test Phân hoạch
from types import SimpleNamespace

import pytest

from pretalx.api.views.mixins import PretalxViewSetMixin

pytestmark = pytest.mark.unit


class _BaseView:
    def get_serializer_context(self):
        return {"base": True}


class _DummyViewSet(PretalxViewSetMixin, _BaseView):
    pass


def _make_view(event, get_params, api_version="v1"):
    view = _DummyViewSet()
    view.api_version = api_version
    view.event = event
    view.request = SimpleNamespace(GET=get_params)
    return view


def test_V2_216_BB_01():
    event = SimpleNamespace(locales=["en", "de"])
    view = _make_view(event=event, get_params={"lang": "de"})

    ctx = view.get_serializer_context()

    assert ctx == {"base": True, "api_version": "v1", "override_locale": "de"}


def test_V2_216_BB_02():
    event = SimpleNamespace(locales=["en", "de"])
    view = _make_view(event=event, get_params={})

    ctx = view.get_serializer_context()

    assert ctx == {"base": True, "api_version": "v1"}
    assert "override_locale" not in ctx


def test_V2_216_BB_03():
    event = SimpleNamespace(locales=["en", "de"])
    view = _make_view(event=event, get_params={"lang": "fr"})

    ctx = view.get_serializer_context()

    assert ctx == {"base": True, "api_version": "v1"}
    assert "override_locale" not in ctx


def test_V2_216_BB_04():
    view = _make_view(event=None, get_params={"lang": "en"})

    ctx = view.get_serializer_context()

    assert ctx == {"base": True, "api_version": "v1"}
    assert "override_locale" not in ctx
