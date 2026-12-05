"""V2-367 (SpeakerAvailabilityForm.__init__) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `event`, `speaker`, `event.cfp.require_availabilities` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

from django import forms

from pretalx.person.interfaces.forms import profile as profile_mod
from pretalx.person.interfaces.forms.profile import SpeakerAvailabilityForm


def _stub_deps(monkeypatch):
    def fake_init(self, *args, **kwargs):
        self.fields = {}

    field_sentinel = object()
    mock_field = MagicMock(return_value=field_sentinel)
    monkeypatch.setattr(forms.Form, "__init__", fake_init)
    monkeypatch.setattr(profile_mod, "AvailabilitiesField", mock_field)
    return mock_field, field_sentinel


def test_V2_367_BB_01_adds_required_availabilities_field(monkeypatch):
    mock_field, sentinel = _stub_deps(monkeypatch)
    event = SimpleNamespace(
        cfp=SimpleNamespace(request_availabilities=True, require_availabilities=True)
    )
    speaker = SimpleNamespace(pk=1)

    form = SpeakerAvailabilityForm(event=event, speaker=speaker)

    assert form.event is event
    assert form.speaker is speaker
    assert form.fields["availabilities"] is sentinel
    mock_field.assert_called_once()
    kwargs = mock_field.call_args.kwargs
    assert kwargs["event"] is event
    assert kwargs["instance"] is speaker
    assert kwargs["required"] is True
    assert str(kwargs["label"]) == "Availability"


def test_V2_367_BB_02_adds_optional_availabilities_field(monkeypatch):
    mock_field, sentinel = _stub_deps(monkeypatch)
    event = SimpleNamespace(
        cfp=SimpleNamespace(request_availabilities=True, require_availabilities=False)
    )
    speaker = SimpleNamespace(pk=2)

    form = SpeakerAvailabilityForm(event=event, speaker=speaker)

    assert form.fields["availabilities"] is sentinel
    assert mock_field.call_args.kwargs["required"] is False


def test_V2_367_BB_03_request_availabilities_false_skips_field(monkeypatch):
    mock_field, _ = _stub_deps(monkeypatch)
    event = SimpleNamespace(
        cfp=SimpleNamespace(request_availabilities=False, require_availabilities=False)
    )
    speaker = SimpleNamespace(pk=3)

    form = SpeakerAvailabilityForm(event=event, speaker=speaker)

    assert "availabilities" not in form.fields
    mock_field.assert_not_called()


def test_V2_367_BB_04_event_none_skips_field(monkeypatch):
    mock_field, _ = _stub_deps(monkeypatch)
    speaker = SimpleNamespace(pk=4)

    form = SpeakerAvailabilityForm(event=None, speaker=speaker)

    assert form.event is None
    assert "availabilities" not in form.fields
    mock_field.assert_not_called()


def test_V2_367_BB_05_speaker_none_skips_field(monkeypatch):
    mock_field, _ = _stub_deps(monkeypatch)
    event = SimpleNamespace(
        cfp=SimpleNamespace(request_availabilities=True, require_availabilities=True)
    )

    form = SpeakerAvailabilityForm(event=event, speaker=None)

    assert form.speaker is None
    assert "availabilities" not in form.fields
    mock_field.assert_not_called()
