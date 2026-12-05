from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.person.interfaces.forms.information import SpeakerInformationForm

_PARENT_FORM_CLS = SpeakerInformationForm.__mro__[1]


def _stub_super_init(monkeypatch):
    def fake_init(self, *args, event=None, **kwargs):
        self.instance = SimpleNamespace(event=None)
        self.fields = {
            "limit_types": SimpleNamespace(queryset=None),
            "limit_tracks": SimpleNamespace(queryset=None),
        }

    monkeypatch.setattr(_PARENT_FORM_CLS, "__init__", fake_init)


def test_V2_366_C2_branch_L17_true_sets_limit_tracks_queryset(monkeypatch):
    """Phủ nhánh L17→L18 (Đúng): event.has_active_tracks=True."""
    _stub_super_init(monkeypatch)
    types_qs = ["type1"]
    tracks_qs = ["track1"]
    event = SimpleNamespace(
        has_active_tracks=True,
        submission_types=SimpleNamespace(all=MagicMock(return_value=types_qs)),
        tracks=SimpleNamespace(all=MagicMock(return_value=tracks_qs)),
    )

    form = SpeakerInformationForm(event=event)

    assert form.instance.event is event
    assert form.fields["limit_types"].queryset == types_qs
    assert form.fields["limit_tracks"].queryset == tracks_qs


def test_V2_366_C2_branch_L17_false_pops_limit_tracks(monkeypatch):
    """Phủ nhánh L17→L20 (Sai): event.has_active_tracks=False."""
    _stub_super_init(monkeypatch)
    types_qs = ["type1"]
    event = SimpleNamespace(
        has_active_tracks=False,
        submission_types=SimpleNamespace(all=MagicMock(return_value=types_qs)),
        tracks=SimpleNamespace(all=MagicMock()),
    )

    form = SpeakerInformationForm(event=event)

    assert form.instance.event is event
    assert form.fields["limit_types"].queryset == types_qs
    assert "limit_tracks" not in form.fields
