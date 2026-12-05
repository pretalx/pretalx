# V2-335 (EventWizard.dispatch) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.core.exceptions import PermissionDenied

from pretalx.orga.views.event import EventWizard

pytestmark = pytest.mark.unit


def test_v2_335_c2_branch_true_raises_permission_denied():
    """Nhánh C2: L616→L617 (Đúng) - has_permission() True và not organisers.exists() True."""
    view = EventWizard()
    view.has_permission = lambda: True
    view.organisers = SimpleNamespace(exists=lambda: False)

    with pytest.raises(PermissionDenied):
        view.dispatch(SimpleNamespace())


def test_v2_335_c2_branch_false_no_permission(monkeypatch):
    """Nhánh C2: L616→L618 (Sai) - has_permission() là False."""
    view = EventWizard()
    view.has_permission = lambda: False
    view.organisers = SimpleNamespace(exists=lambda: False)
    super_mock = MagicMock(return_value="OK")
    monkeypatch.setattr(EventWizard.__mro__[1], "dispatch", super_mock, raising=False)

    req = SimpleNamespace()
    assert view.dispatch(req, "a", b=2) == "OK"
    super_mock.assert_called_once_with(req, "a", b=2)


def test_v2_335_c2_branch_false_organisers_exist(monkeypatch):
    """Nhánh C2: L616→L618 (Sai) - has_permission() True nhưng organisers.exists() True."""
    view = EventWizard()
    view.has_permission = lambda: True
    view.organisers = SimpleNamespace(exists=lambda: True)
    super_mock = MagicMock(return_value="OK")
    monkeypatch.setattr(EventWizard.__mro__[1], "dispatch", super_mock, raising=False)

    req = SimpleNamespace()
    assert view.dispatch(req) == "OK"
    super_mock.assert_called_once_with(req)
