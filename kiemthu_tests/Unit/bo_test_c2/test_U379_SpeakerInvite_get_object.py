# U379 (SpeakerInvite.get_object) — Bộ test Hộp trắng (C2)
from contextlib import nullcontext
from types import SimpleNamespace
import pytest
from django.http import Http404
from pretalx.orga.views import speaker as speaker_views
from pretalx.orga.views.speaker import (
    SpeakerCreate,
    SpeakerDetail,
    SpeakerInvite,
    SpeakerViewMixin,
)


pytestmark = pytest.mark.unit

class _DummyQueuedMails:
    def __init__(self, none_result="none-qs", final_result="sent-qs"):
        self._none_result = none_result
        self._final_result = final_result
        self.calls = []

    def none(self):
        self.calls.append(("none",))
        return self._none_result

    def filter(self, **kwargs):
        self.calls.append(("filter", kwargs))
        return self

    def distinct(self):
        self.calls.append(("distinct",))
        return self

    def order_by(self, *args):
        self.calls.append(("order_by", args))
        return self._final_result


def test_speaker_invite_get_object_raises_404_when_user_exists(monkeypatch):
    speaker_obj = SimpleNamespace(user_id=99)
    monkeypatch.setattr(SpeakerViewMixin, "get_object", lambda self: speaker_obj)
    view = SpeakerInvite()

    with pytest.raises(Http404):
        view.get_object()


def test_speaker_invite_get_object_returns_speaker_without_user(monkeypatch):
    speaker_obj = SimpleNamespace(user_id=None)
    monkeypatch.setattr(SpeakerViewMixin, "get_object", lambda self: speaker_obj)
    view = SpeakerInvite()

    assert view.get_object() is speaker_obj
