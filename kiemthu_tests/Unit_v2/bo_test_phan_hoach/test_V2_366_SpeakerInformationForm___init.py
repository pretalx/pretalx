"""V2-366 (SpeakerInformationForm.__init__) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `event`, `event.has_active_tracks` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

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


def test_V2_366_BB_01_active_tracks_sets_both_querysets(monkeypatch):
    _stub_super_init(monkeypatch)
    types_qs = ["talk", "workshop"]
    tracks_qs = ["backend", "frontend"]
    event = SimpleNamespace(
        has_active_tracks=True,
        submission_types=SimpleNamespace(all=MagicMock(return_value=types_qs)),
        tracks=SimpleNamespace(all=MagicMock(return_value=tracks_qs)),
    )

    form = SpeakerInformationForm(event=event)

    assert form.instance.event is event
    assert form.fields["limit_types"].queryset == types_qs
    assert form.fields["limit_tracks"].queryset == tracks_qs


def test_V2_366_BB_02_no_active_tracks_pops_limit_tracks(monkeypatch):
    _stub_super_init(monkeypatch)
    types_qs = ["talk"]
    tracks_mock = MagicMock()
    event = SimpleNamespace(
        has_active_tracks=False,
        submission_types=SimpleNamespace(all=MagicMock(return_value=types_qs)),
        tracks=SimpleNamespace(all=tracks_mock),
    )

    form = SpeakerInformationForm(event=event)

    assert form.instance.event is event
    assert form.fields["limit_types"].queryset == types_qs
    assert "limit_tracks" not in form.fields
    tracks_mock.assert_not_called()


def test_V2_366_BB_03_event_none_raises_attribute_error(monkeypatch):
    _stub_super_init(monkeypatch)

    with pytest.raises(AttributeError):
        SpeakerInformationForm(event=None)
