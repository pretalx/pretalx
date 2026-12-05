"""V2-305 (WriteSessionMailForm.__init__) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `event.locales` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-305 (WriteSessionMailForm.__init__) — Bộ test Giá trị biên & Cận biên (BVA)
from types import SimpleNamespace

import pytest

from pretalx.mail.interfaces.forms import compose as compose_module
from pretalx.mail.interfaces.forms.compose import (
    WriteMailBaseForm,
    WriteSessionMailForm,
)

pytestmark = pytest.mark.unit


def _init_with_locales(monkeypatch, locales):
    event = SimpleNamespace(
        locales=list(locales),
        submissions=SimpleNamespace(none=lambda: [], order_by=lambda field: []),
    )

    def fake_super_init(self, *args, event=None, **kwargs):
        self.fields = {
            "submissions": SimpleNamespace(choices=[]),
            "speakers": SimpleNamespace(queryset=None, label_from_instance=None),
            "subject": SimpleNamespace(help_text=""),
        }

    monkeypatch.setattr(WriteMailBaseForm, "__init__", fake_super_init)
    monkeypatch.setattr(compose_module, "submitters_for_event", lambda ev, include_bare=True: [])
    monkeypatch.setattr(
        compose_module,
        "filter_reachable",
        lambda qs: SimpleNamespace(order_by=lambda expr: []),
    )

    form = WriteSessionMailForm.__new__(WriteSessionMailForm)
    WriteSessionMailForm.__init__(form, event=event)
    return form


def test_V2_305_BB_03_near_boundary_zero_locales(monkeypatch):
    form = _init_with_locales(monkeypatch, [])
    assert form.fields["subject"].help_text == ""


def test_V2_305_BB_04_boundary_one_locale(monkeypatch):
    form = _init_with_locales(monkeypatch, ["en"])
    assert form.fields["subject"].help_text == ""


def test_V2_305_BB_05_near_boundary_two_locales(monkeypatch):
    form = _init_with_locales(monkeypatch, ["en", "de"])
    assert "multiple languages" in str(form.fields["subject"].help_text)
