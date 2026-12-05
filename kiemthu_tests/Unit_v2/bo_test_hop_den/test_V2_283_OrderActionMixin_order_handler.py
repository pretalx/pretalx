"""V2-283 (OrderActionMixin.order_handler) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.POST["order"]
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pretalx.common.views.mixins as mixins_mod

from pretalx.common.views.mixins import OrderActionMixin

def test_V2_283_BB_01_reorders_when_order_provided(monkeypatch):
    reorder = MagicMock()
    monkeypatch.setattr(mixins_mod, "reorder_queryset", reorder)

    qs = object()
    response = object()
    list_mock = MagicMock(return_value=response)
    view = SimpleNamespace(get_queryset=lambda: qs, list=list_mock)
    req = SimpleNamespace(POST={"order": "3,1,2"})

    result = OrderActionMixin.order_handler(view, req, "a", k=1)

    reorder.assert_called_once_with(qs, ["3", "1", "2"])
    list_mock.assert_called_once_with(req, "a", k=1)
    assert result is response

def test_V2_283_BB_02_skips_reorder_when_order_missing(monkeypatch):
    reorder = MagicMock()
    monkeypatch.setattr(mixins_mod, "reorder_queryset", reorder)

    response = object()
    list_mock = MagicMock(return_value=response)
    view = SimpleNamespace(get_queryset=MagicMock(), list=list_mock)
    req = SimpleNamespace(POST={})

    result = OrderActionMixin.order_handler(view, req)

    reorder.assert_not_called()
    list_mock.assert_called_once_with(req)
    assert result is response

def test_V2_283_BB_03_skips_reorder_when_order_empty(monkeypatch):
    reorder = MagicMock()
    monkeypatch.setattr(mixins_mod, "reorder_queryset", reorder)

    response = object()
    list_mock = MagicMock(return_value=response)
    view = SimpleNamespace(get_queryset=MagicMock(), list=list_mock)
    req = SimpleNamespace(POST={"order": ""})

    result = OrderActionMixin.order_handler(view, req)

    reorder.assert_not_called()
    list_mock.assert_called_once_with(req)
    assert result is response
