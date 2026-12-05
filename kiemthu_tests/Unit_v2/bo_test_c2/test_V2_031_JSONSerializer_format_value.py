# V2-031 (JSONSerializer.format_value) — Bộ test Hộp trắng (C2)
import datetime as dt
from decimal import Decimal

import pytest
from i18nfield.strings import LazyI18nString

from pretalx.common.tables import export as export_mod
from pretalx.common.tables.export import JSONSerializer

pytestmark = pytest.mark.unit


class _StubSerializer(JSONSerializer):
    def __init__(self, locale=None):
        self.locale = locale


def test_c2_L170_true_locale_true_and_false():
    """Phủ nhánh: L170->L171 (Đúng) với cả self.locale truthy và falsy."""
    val = LazyI18nString({"en": "Hi"})
    assert _StubSerializer(locale="en").format_value(val) == "Hi"
    assert _StubSerializer(locale=None).format_value(val) is val


def test_c2_L172_true_collection():
    """Phủ nhánh: L170->L172 (Sai), L172->L173 (Đúng)."""
    assert _StubSerializer().format_value([1, 2]) == [1, 2]
    assert _StubSerializer().format_value(()) == []


def test_c2_L174_true_datetime(monkeypatch):
    """Phủ nhánh: L172->L174 (Sai), L174->L175 (Đúng)."""
    d = dt.datetime(2026, 6, 1, 9, 0, tzinfo=dt.UTC)
    monkeypatch.setattr(export_mod, "_localize_datetime", lambda x: x)
    assert _StubSerializer().format_value(d) == "2026-06-01T09:00:00+00:00"


def test_c2_L176_true_date_and_time():
    """Phủ nhánh: L174->L176 (Sai), L176->L177 (Đúng)."""
    assert _StubSerializer().format_value(dt.date(2026, 6, 1)) == "2026-06-01"
    assert _StubSerializer().format_value(dt.time(8, 0, 0)) == "08:00:00"


def test_c2_L178_true_decimal():
    """Phủ nhánh: L176->L178 (Sai), L178->L179 (Đúng)."""
    assert _StubSerializer().format_value(Decimal("9.99")) == "9.99"


def test_c2_L180_true_primitive():
    """Phủ nhánh: L178->L180 (Sai), L180->L181 (Đúng)."""
    assert _StubSerializer().format_value(None) is None
    assert _StubSerializer().format_value(False) is False


def test_c2_L180_false_other_object():
    """Phủ nhánh: L180->L182 (Sai)."""
    assert _StubSerializer().format_value(object())
