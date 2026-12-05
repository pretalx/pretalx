# V2-241 (AvailabilitiesField.__init__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django import forms

from pretalx.common.forms.fields import AvailabilitiesField

pytestmark = pytest.mark.unit


def test_V2_241_C2_branch_L512_true_serializes_initial(monkeypatch):
    """Nhánh L512→L513 (Đúng): 'initial' not in kwargs and self.instance and self.event."""
    super_kwargs = {}

    def fake_super_init(self, *args, **kwargs):
        super_kwargs.update(kwargs)

    monkeypatch.setattr(forms.CharField, "__init__", fake_super_init)
    monkeypatch.setattr(AvailabilitiesField, "_serialize", lambda self, ev, inst: "serialized")

    ev = SimpleNamespace(id=1)
    inst = SimpleNamespace(id=2)
    field = AvailabilitiesField(event=ev, instance=inst, resolution=30)

    assert field.event is ev
    assert field.instance is inst
    assert field.resolution == 30
    assert super_kwargs["initial"] == "serialized"
    assert super_kwargs["help_text"] == AvailabilitiesField.default_help_text


def test_V2_241_C2_branch_L512_false_skips_serialize(monkeypatch):
    """Nhánh L512→L515 (Sai): không gọi _serialize khi đã có 'initial' hoặc thiếu event/instance."""
    super_kwargs = {}

    def fake_super_init(self, *args, **kwargs):
        super_kwargs.update(kwargs)

    monkeypatch.setattr(forms.CharField, "__init__", fake_super_init)
    monkeypatch.setattr(
        AvailabilitiesField,
        "_serialize",
        lambda self, ev, inst: (_ for _ in ()).throw(AssertionError("must not be called")),
    )

    AvailabilitiesField(event=None, instance=None, help_text="custom")

    assert "initial" not in super_kwargs
    assert super_kwargs["help_text"] == "custom"
