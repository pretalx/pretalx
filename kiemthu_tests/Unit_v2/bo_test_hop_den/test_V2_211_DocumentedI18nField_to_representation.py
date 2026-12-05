"""V2-211 (DocumentedI18nField.to_representation) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.parent.context, value
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
