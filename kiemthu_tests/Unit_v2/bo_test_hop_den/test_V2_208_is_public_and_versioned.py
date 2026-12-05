"""V2-208 (is_public_and_versioned) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): version, request.GET["v"], request.event (trạng thái is_widget_visible)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from pretalx.agenda.views import widget as widget_views

from pretalx.agenda.views.widget import is_public_and_versioned

def test_V2_208_BB_01(monkeypatch):
    vis = MagicMock(return_value=True)
    monkeypatch.setattr(widget_views, "is_widget_visible", vis)
    req = SimpleNamespace(GET={}, event=object())

    assert is_public_and_versioned(req, req.event, version="wip") is False
    vis.assert_not_called()

def test_V2_208_BB_02(monkeypatch):
    vis = MagicMock(return_value=True)
    monkeypatch.setattr(widget_views, "is_widget_visible", vis)
    req = SimpleNamespace(GET={"v": "wip"}, event=object())

    assert is_public_and_versioned(req, req.event, version=None) is False
    vis.assert_not_called()

def test_V2_208_BB_03(monkeypatch):
    vis = MagicMock(return_value=True)
    monkeypatch.setattr(widget_views, "is_widget_visible", vis)
    req = SimpleNamespace(GET={"v": "wip"}, event=object())

    assert is_public_and_versioned(req, req.event, version="v1") is True
    vis.assert_called_once_with(None, req.event)

def test_V2_208_BB_04(monkeypatch):
    vis = MagicMock(return_value=False)
    monkeypatch.setattr(widget_views, "is_widget_visible", vis)
    req = SimpleNamespace(GET={}, event=object())

    assert is_public_and_versioned(req, req.event, version="") is False
    vis.assert_called_once_with(None, req.event)
