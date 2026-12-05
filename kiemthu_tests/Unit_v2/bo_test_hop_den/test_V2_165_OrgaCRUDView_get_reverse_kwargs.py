"""V2-165 (OrgaCRUDView.get_reverse_kwargs) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.event, self.organiser, *args, **kwargs
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.common.views.generic import CRUDView, OrgaCRUDView

pytestmark = pytest.mark.unit

def _make_view(event=None, organiser=None):
    view = OrgaCRUDView.__new__(OrgaCRUDView)
    view.request = SimpleNamespace(event=event, organiser=organiser)
    return view

def test_V2_165_BB_01(monkeypatch):
    monkeypatch.setattr(CRUDView, "get_reverse_kwargs", lambda self, *a, **kw: {"pk": 1})
    view = _make_view(event=SimpleNamespace(slug="conf2026"), organiser=None)
    assert view.get_reverse_kwargs() == {"pk": 1, "event": "conf2026"}

def test_V2_165_BB_02(monkeypatch):
    received = []

    def fake_super(self, *args, **kwargs):
        received.append((args, kwargs))
        return {"pk": 2}

    monkeypatch.setattr(CRUDView, "get_reverse_kwargs", fake_super)
    view = _make_view(
        event=SimpleNamespace(slug="conf2026"),
        organiser=SimpleNamespace(slug="org1"),
    )
    result = view.get_reverse_kwargs("a", extra=1)
    assert result == {"pk": 2, "event": "conf2026"}
    assert "organiser" not in result
    assert received == [(("a",), {"extra": 1})]

def test_V2_165_BB_03(monkeypatch):
    monkeypatch.setattr(CRUDView, "get_reverse_kwargs", lambda self, *a, **kw: {"pk": 3})
    view = _make_view(event=None, organiser=SimpleNamespace(slug="org1"))
    assert view.get_reverse_kwargs() == {"pk": 3, "organiser": "org1"}

def test_V2_165_BB_04(monkeypatch):
    monkeypatch.setattr(CRUDView, "get_reverse_kwargs", lambda self, *a, **kw: {"pk": 4})
    view = _make_view(event=None, organiser=None)
    assert view.get_reverse_kwargs() == {"pk": 4}
