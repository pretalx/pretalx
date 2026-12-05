# V2-283 (OrderActionMixin.order_handler) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
import pretalx.common.views.mixins as mixins_mod
from pretalx.common.views.mixins import OrderActionMixin

pytestmark = pytest.mark.unit


def test_c2_branch_order_truthy(monkeypatch):
    # Phủ nhánh L485→L486 (Đúng)
    reorder = MagicMock()
    monkeypatch.setattr(mixins_mod, "reorder_queryset", reorder)

    qs = object()
    resp = object()
    view = SimpleNamespace(get_queryset=lambda: qs, list=MagicMock(return_value=resp))
    req = SimpleNamespace(POST={"order": "10,20"})

    assert OrderActionMixin.order_handler(view, req) is resp
    reorder.assert_called_once_with(qs, ["10", "20"])


def test_c2_branch_order_falsy(monkeypatch):
    # Phủ nhánh L485→L487 (Sai)
    reorder = MagicMock()
    monkeypatch.setattr(mixins_mod, "reorder_queryset", reorder)

    resp = object()
    view = SimpleNamespace(get_queryset=MagicMock(), list=MagicMock(return_value=resp))
    req = SimpleNamespace(POST={})

    assert OrderActionMixin.order_handler(view, req) is resp
    reorder.assert_not_called()
