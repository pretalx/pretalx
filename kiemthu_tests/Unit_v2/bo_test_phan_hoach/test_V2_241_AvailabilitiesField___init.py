"""V2-241 (AvailabilitiesField.__init__) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `event`, `instance`, `kwargs["initial"]`, `kwargs["help_text"]` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-241 (AvailabilitiesField.__init__) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest

from pretalx.common.forms.fields import AvailabilitiesField

pytestmark = pytest.mark.unit


def test_V2_241_BB_01_auto_serializes_initial_and_sets_default_help_text(monkeypatch):
    calls = []

    def fake_serialize(self, ev, inst):
        calls.append((ev, inst))
        return '{"availabilities": []}'

    monkeypatch.setattr(AvailabilitiesField, "_serialize", fake_serialize)
    ev = SimpleNamespace(slug="ev")
    inst = SimpleNamespace(pk=1)

    field = AvailabilitiesField(event=ev, instance=inst, resolution="15m")

    assert calls == [(ev, inst)]
    assert field.event is ev
    assert field.instance is inst
    assert field.resolution == "15m"
    assert field.initial == '{"availabilities": []}'
    assert field.help_text == AvailabilitiesField.default_help_text
    assert field.added_help_text == AvailabilitiesField.default_help_text


def test_V2_241_BB_02_preserves_explicit_initial_and_help_text(monkeypatch):
    monkeypatch.setattr(
        AvailabilitiesField,
        "_serialize",
        lambda self, ev, inst: (_ for _ in ()).throw(AssertionError("should not serialize")),
    )
    ev = SimpleNamespace(slug="ev")
    inst = SimpleNamespace(pk=1)

    field = AvailabilitiesField(
        event=ev, instance=inst, initial="custom", help_text="My help"
    )

    assert field.initial == "custom"
    assert field.help_text == "My help"
    assert field.added_help_text == AvailabilitiesField.default_help_text


def test_V2_241_BB_03_missing_event_skips_serialize(monkeypatch):
    monkeypatch.setattr(
        AvailabilitiesField,
        "_serialize",
        lambda self, ev, inst: (_ for _ in ()).throw(AssertionError("should not serialize")),
    )
    field = AvailabilitiesField(event=None, instance=SimpleNamespace(pk=1))
    assert field.initial is None


def test_V2_241_BB_04_missing_instance_skips_serialize(monkeypatch):
    monkeypatch.setattr(
        AvailabilitiesField,
        "_serialize",
        lambda self, ev, inst: (_ for _ in ()).throw(AssertionError("should not serialize")),
    )
    field = AvailabilitiesField(event=SimpleNamespace(slug="ev"), instance=None)
    assert field.initial is None
