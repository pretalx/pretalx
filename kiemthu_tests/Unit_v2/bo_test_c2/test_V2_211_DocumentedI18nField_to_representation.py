# V2-211 (DocumentedI18nField.to_representation) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from i18nfield.rest_framework import I18nField

from pretalx.api.serializers.mixins import DocumentedI18nField

pytestmark = pytest.mark.unit


def test_V2_211_C2_branch_L34_true_override_locale_returns_str(monkeypatch):
    super_mock = MagicMock(return_value={"en": "Hello"})
    monkeypatch.setattr(I18nField, "to_representation", super_mock)

    field = DocumentedI18nField()
    field.parent = SimpleNamespace(context={"override_locale": "en"})

    result = field.to_representation(12345)

    assert result == "12345"
    super_mock.assert_not_called()


def test_V2_211_C2_branch_L34_false_no_override_calls_super(monkeypatch):
    super_mock = MagicMock(return_value={"en": "Hello"})
    monkeypatch.setattr(I18nField, "to_representation", super_mock)

    field = DocumentedI18nField()
    field.parent = SimpleNamespace(context={"override_locale": ""})
    value = {"en": "Hello"}

    result = field.to_representation(value)

    assert result == {"en": "Hello"}
    super_mock.assert_called_once_with(value)
