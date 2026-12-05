"""V2-112 (Event.named_plugin_locales) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `register_locales.send(sender=self)`, Phần tử `locale` trong `locales`, `self.named_locales` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-112 (Event.named_plugin_locales) — Bộ test Hộp đen: Phân hoạch
from types import SimpleNamespace
import pytest
from pretalx.event.models import event as event_model


pytestmark = pytest.mark.unit


def _run(monkeypatch, responses, named_locales=()):
    ev = SimpleNamespace(named_locales=named_locales)
    monkeypatch.setattr(
        event_model.register_locales,
        "send",
        lambda sender: responses if sender is ev else [],
    )
    return event_model.Event.named_plugin_locales.func(ev)


def test_V2_112_BB_01_no_receivers(monkeypatch):
    assert _run(monkeypatch, []) == {}


def test_V2_112_BB_02_receiver_with_empty_locales(monkeypatch):
    assert _run(monkeypatch, [(object(), [])]) == {}


def test_V2_112_BB_03_tuple_locale(monkeypatch):
    assert _run(monkeypatch, [(object(), [("tlh", "Klingon")])]) == {"tlh": "Klingon"}


def test_V2_112_BB_04_string_locale_from_language_names(monkeypatch):
    result = _run(monkeypatch, [(object(), ["en"])])
    assert result == {"en": event_model.LANGUAGE_NAMES["en"]}


def test_V2_112_BB_05_string_locale_overridden_by_named_locales(monkeypatch):
    original_en = event_model.LANGUAGE_NAMES["en"]
    result = _run(
        monkeypatch,
        [(object(), ["en"])],
        named_locales=[("en", "Custom English")],
    )
    assert result == {"en": "Custom English"}
    assert event_model.LANGUAGE_NAMES["en"] == original_en


def test_V2_112_BB_06_unknown_string_locale_falls_back_to_code(monkeypatch):
    assert _run(monkeypatch, [(object(), ["xx-unknown"])]) == {
        "xx-unknown": "xx-unknown"
    }
