# V2-349 (SpeakerPasswordReset.get_object) — Bộ test Phân hoạch (Equivalence Partitioning)
from types import SimpleNamespace

import pytest
from django.http import Http404

from pretalx.orga.views.speaker import SpeakerPasswordReset, SpeakerViewMixin

pytestmark = pytest.mark.unit


def test_V2_349_BB_01_speaker_with_user_returns_speaker(monkeypatch):
    speaker = SimpleNamespace(pk=1, user=SimpleNamespace(pk=10, email="s@example.com"))
    monkeypatch.setattr(SpeakerViewMixin, "get_object", lambda self: speaker)

    view = SpeakerPasswordReset()

    assert view.get_object() is speaker


def test_V2_349_BB_02_speaker_without_user_raises_http404(monkeypatch):
    speaker = SimpleNamespace(pk=2, user=None)
    monkeypatch.setattr(SpeakerViewMixin, "get_object", lambda self: speaker)

    view = SpeakerPasswordReset()

    with pytest.raises(Http404):
        view.get_object()
