# V2-349 (SpeakerPasswordReset.get_object) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest
from django.http import Http404

from pretalx.orga.views.speaker import SpeakerPasswordReset, SpeakerViewMixin

pytestmark = pytest.mark.unit


def test_c2_branch_L245_to_L246_no_user_raises_http404(monkeypatch):
    """Phủ nhánh L245->L246 (Đúng): not speaker.user -> raise Http404."""
    monkeypatch.setattr(
        SpeakerViewMixin, "get_object", lambda self: SimpleNamespace(user=None)
    )

    view = SpeakerPasswordReset()

    with pytest.raises(Http404):
        view.get_object()


def test_c2_branch_L245_to_L247_has_user_returns_speaker(monkeypatch):
    """Phủ nhánh L245->L247 (Sai): speaker.user truthy -> return speaker."""
    speaker = SimpleNamespace(user=SimpleNamespace(pk=5))
    monkeypatch.setattr(SpeakerViewMixin, "get_object", lambda self: speaker)

    view = SpeakerPasswordReset()

    assert view.get_object() is speaker
