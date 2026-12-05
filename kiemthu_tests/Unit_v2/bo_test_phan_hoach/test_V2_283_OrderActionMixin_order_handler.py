# V2-283 (OrderActionMixin.order_handler) — Bộ test Phân hoạch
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
