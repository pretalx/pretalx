# V2-276 (CRUDView.reverse) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.common.views import generic as generic_module
from pretalx.common.views.generic import CRUDView

pytestmark = pytest.mark.unit


def test_c2_branch_L496_L497_with_namespace(monkeypatch):
    calls = []
    monkeypatch.setattr(
        generic_module,
        "reverse",
        lambda name, kwargs=None: (calls.append((name, kwargs)) or "/ns/url"),
    )
    obj = SimpleNamespace(pk=3)
    view = SimpleNamespace(
        url_name="item",
        namespace="orga",
        get_reverse_kwargs=MagicMock(return_value={"pk": 3}),
    )

    assert CRUDView.reverse(view, "edit", instance=obj) == "/ns/url"
    assert calls == [("orga:item.edit", {"pk": 3})]
    view.get_reverse_kwargs.assert_called_once_with("edit", obj)


def test_c2_branch_L496_L498_without_namespace(monkeypatch):
    calls = []
    monkeypatch.setattr(
        generic_module,
        "reverse",
        lambda name, kwargs=None: (calls.append((name, kwargs)) or "/plain/url"),
    )
    view = SimpleNamespace(
        url_name="item",
        namespace=None,
        get_reverse_kwargs=MagicMock(return_value={}),
    )

    assert CRUDView.reverse(view, "list") == "/plain/url"
    assert calls == [("item.list", {})]
    view.get_reverse_kwargs.assert_called_once_with("list", None)
