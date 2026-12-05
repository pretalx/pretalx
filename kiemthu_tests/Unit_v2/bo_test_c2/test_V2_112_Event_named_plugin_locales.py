# V2-112 (Event.named_plugin_locales) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.event.models import event as event_model


pytestmark = pytest.mark.unit


def test_c2_outer_loop_zero_iterations(monkeypatch):
    # Phủ L518→L524 (thoát vòng ngoài 0 lần)
    ev = SimpleNamespace(named_locales=[])
    monkeypatch.setattr(event_model.register_locales, "send", lambda sender: [])
    assert event_model.Event.named_plugin_locales.func(ev) == {}


def test_c2_inner_loop_zero_and_both_isinstance_branches(monkeypatch):
    # Phủ L518→L519 (lặp nhiều lần), L519→L518 (thoát vòng trong 0 lần & sau lặp),
    # L519→L520 (lặp vòng trong), L520→L521 (Đúng: tuple), L520→L523 (Sai: str)
    ev = SimpleNamespace(named_locales=[("custom", "Custom Name")])
    monkeypatch.setattr(
        event_model.register_locales,
        "send",
        lambda sender: [
            (object(), []),
            (object(), [("tlh", "Klingon"), "custom", "unknown-code"]),
        ],
    )
    result = event_model.Event.named_plugin_locales.func(ev)
    assert result == {
        "tlh": "Klingon",
        "custom": "Custom Name",
        "unknown-code": "unknown-code",
    }
