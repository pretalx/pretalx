from types import SimpleNamespace
from unittest.mock import MagicMock

from django import forms

from pretalx.person.interfaces.forms import profile as profile_mod
from pretalx.person.interfaces.forms.profile import SpeakerAvailabilityForm


def _stub_deps(monkeypatch):
    def fake_init(self, *args, **kwargs):
        self.fields = {}

    sentinel = object()
    mock_field = MagicMock(return_value=sentinel)
    monkeypatch.setattr(forms.Form, "__init__", fake_init)
    monkeypatch.setattr(profile_mod, "AvailabilitiesField", mock_field)
    return mock_field, sentinel


def test_V2_367_C2_branch_L192_true_adds_availabilities(monkeypatch):
    """Phủ nhánh L192→L193 (Đúng): event, speaker và request_availabilities đều truthy."""
    mock_field, sentinel = _stub_deps(monkeypatch)
    event = SimpleNamespace(
        cfp=SimpleNamespace(request_availabilities=True, require_availabilities=True)
    )
    speaker = SimpleNamespace(pk=1)

    form = SpeakerAvailabilityForm(event=event, speaker=speaker)

    assert form.fields["availabilities"] is sentinel
    mock_field.assert_called_once()


def test_V2_367_C2_branch_L192_false_exits_without_field(monkeypatch):
    """Phủ nhánh L192→thoát hàm (Sai): điều kiện if sai."""
    mock_field, _ = _stub_deps(monkeypatch)
    event = SimpleNamespace(
        cfp=SimpleNamespace(request_availabilities=False, require_availabilities=False)
    )

    form = SpeakerAvailabilityForm(event=event, speaker=SimpleNamespace(pk=1))
    assert "availabilities" not in form.fields
    mock_field.assert_not_called()

    form_no_event = SpeakerAvailabilityForm(event=None, speaker=SimpleNamespace(pk=1))
    assert "availabilities" not in form_no_event.fields

    form_no_speaker = SpeakerAvailabilityForm(event=event, speaker=None)
    assert "availabilities" not in form_no_speaker.fields
