# V2-215 (SubmitterAccessCodeViewSet.perform_destroy) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from rest_framework import exceptions

from pretalx.api.views import access_code as access_code_module
from pretalx.api.views.access_code import SubmitterAccessCodeViewSet
from pretalx.api.views.mixins import PretalxViewSetMixin

pytestmark = pytest.mark.unit


def test_V2_215_C2_branch_L52_true_cannot_delete_raises(monkeypatch):
    can_delete_mock = MagicMock(return_value=False)
    super_destroy = MagicMock()
    monkeypatch.setattr(access_code_module, "can_delete_access_code", can_delete_mock)
    monkeypatch.setattr(PretalxViewSetMixin, "perform_destroy", super_destroy)

    view = SubmitterAccessCodeViewSet.__new__(SubmitterAccessCodeViewSet)
    instance = SimpleNamespace(code="USED")

    with pytest.raises(
        exceptions.ValidationError,
        match="You cannot delete an access code that has been used already.",
    ):
        view.perform_destroy(instance)

    can_delete_mock.assert_called_once_with(instance)
    super_destroy.assert_not_called()


def test_V2_215_C2_branch_L52_false_can_delete_calls_super(monkeypatch):
    can_delete_mock = MagicMock(return_value=True)
    super_destroy = MagicMock()
    monkeypatch.setattr(access_code_module, "can_delete_access_code", can_delete_mock)
    monkeypatch.setattr(PretalxViewSetMixin, "perform_destroy", super_destroy)

    view = SubmitterAccessCodeViewSet.__new__(SubmitterAccessCodeViewSet)
    instance = SimpleNamespace(code="UNUSED")

    view.perform_destroy(instance)

    can_delete_mock.assert_called_once_with(instance)
    super_destroy.assert_called_once_with(instance)
