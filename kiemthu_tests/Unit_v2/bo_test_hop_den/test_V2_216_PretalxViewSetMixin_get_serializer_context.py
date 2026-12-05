"""V2-216 (PretalxViewSetMixin.get_serializer_context) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.event, self.request.GET["lang"], self.api_version
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
