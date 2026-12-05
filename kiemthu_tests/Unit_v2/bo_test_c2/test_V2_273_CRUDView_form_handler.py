# V2-273 (CRUDView.form_handler) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.db import transaction

from pretalx.common.views.generic import CRUDView

pytestmark = pytest.mark.unit


def _stub_atomic(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *args: False)


def test_c2_branch_L396_L397_form_valid(monkeypatch):
    _stub_atomic(monkeypatch)
    form = SimpleNamespace(is_valid=lambda: True)
    sentinel = object()
    view = SimpleNamespace(
        object=None,
        get_form=MagicMock(return_value=form),
        form_valid=MagicMock(return_value=sentinel),
        form_invalid=MagicMock(),
    )
    request = SimpleNamespace(POST={"a": "1"}, FILES={})

    assert CRUDView.form_handler(view, request) is sentinel
    view.form_valid.assert_called_once_with(form)
    view.form_invalid.assert_not_called()


def test_c2_branch_L396_L398_form_invalid(monkeypatch):
    _stub_atomic(monkeypatch)
    form = SimpleNamespace(is_valid=lambda: False)
    sentinel = object()
    view = SimpleNamespace(
        object=SimpleNamespace(pk=1),
        get_form=MagicMock(return_value=form),
        form_valid=MagicMock(),
        form_invalid=MagicMock(return_value=sentinel),
    )
    request = SimpleNamespace(POST={}, FILES={})

    assert CRUDView.form_handler(view, request) is sentinel
    view.form_invalid.assert_called_once_with(form)
    view.form_valid.assert_not_called()
