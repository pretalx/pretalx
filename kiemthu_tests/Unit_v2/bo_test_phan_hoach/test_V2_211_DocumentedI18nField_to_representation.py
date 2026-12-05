"""V2-211 (DocumentedI18nField.to_representation) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.parent.context`, `value` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-211 (DocumentedI18nField.to_representation) — Bộ test Phân hoạch
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from i18nfield.rest_framework import I18nField

from pretalx.api.serializers.mixins import DocumentedI18nField

pytestmark = pytest.mark.unit


class _DummyValue:
    def __str__(self):
        return "Hallo Welt"


def test_V2_211_BB_01(monkeypatch):
    super_mock = MagicMock(return_value={"en": "Hello World"})
    monkeypatch.setattr(I18nField, "to_representation", super_mock)

    field = DocumentedI18nField()
    field.parent = SimpleNamespace(context={"override_locale": "de"})

    result = field.to_representation(_DummyValue())

    assert result == "Hallo Welt"
    super_mock.assert_not_called()


def test_V2_211_BB_02(monkeypatch):
    super_mock = MagicMock(return_value={"en": "Hello World"})
    monkeypatch.setattr(I18nField, "to_representation", super_mock)

    field = DocumentedI18nField()
    field.parent = SimpleNamespace(context={})
    value = _DummyValue()

    result = field.to_representation(value)

    assert result == {"en": "Hello World"}
    super_mock.assert_called_once_with(value)


def test_V2_211_BB_03(monkeypatch):
    super_mock = MagicMock(return_value={"en": "Hello World"})
    monkeypatch.setattr(I18nField, "to_representation", super_mock)

    field = DocumentedI18nField()
    field.parent = None
    value = _DummyValue()

    result = field.to_representation(value)

    assert result == {"en": "Hello World"}
    super_mock.assert_called_once_with(value)
