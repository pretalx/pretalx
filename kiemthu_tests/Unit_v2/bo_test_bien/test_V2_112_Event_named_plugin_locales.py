"""V2-112 (Event.named_plugin_locales) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `register_locales.send(sender=self)` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-112 (Event.named_plugin_locales) — Bộ test Hộp đen: Giá trị biên & Cận biên
from types import SimpleNamespace
import pytest
from pretalx.event.models import event as event_model


pytestmark = pytest.mark.unit


def _run(monkeypatch, responses):
    ev = SimpleNamespace(named_locales=[])
    monkeypatch.setattr(event_model.register_locales, "send", lambda sender: responses)
    return event_model.Event.named_plugin_locales.func(ev)


def test_V2_112_BVA_01_zero_receivers(monkeypatch):
    assert _run(monkeypatch, []) == {}


def test_V2_112_BVA_02_one_receiver_zero_locales(monkeypatch):
    assert _run(monkeypatch, [(object(), [])]) == {}


def test_V2_112_BVA_03_one_receiver_one_locale(monkeypatch):
    assert _run(monkeypatch, [(object(), [("tlh", "Klingon")])]) == {"tlh": "Klingon"}


def test_V2_112_BVA_04_two_receivers_two_locales_each(monkeypatch):
    result = _run(
        monkeypatch,
        [
            (object(), [("a", "A"), "zz"]),
            (object(), [("b", "B"), "yy"]),
        ],
    )
    assert result == {"a": "A", "zz": "zz", "b": "B", "yy": "yy"}
