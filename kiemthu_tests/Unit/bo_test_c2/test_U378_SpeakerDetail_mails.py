# U378 (SpeakerDetail.mails) — Bộ test Hộp trắng (C2)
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


def test_speaker_detail_mails_returns_empty_when_history_hidden():
    queued_mails = _DummyQueuedMails()
    view = SpeakerDetail()
    view.can_view_history = False
    view.request = SimpleNamespace(event=SimpleNamespace(queued_mails=queued_mails))

    result = view.mails

    assert result == "none-qs"
    assert queued_mails.calls == [("none",)]


def test_speaker_detail_mails_filters_sent_mails_when_history_visible():
    queued_mails = _DummyQueuedMails()
    speaker_obj = SimpleNamespace(pk=7)
    view = SpeakerDetail()
    view.can_view_history = True
    view.object = speaker_obj
    view.request = SimpleNamespace(event=SimpleNamespace(queued_mails=queued_mails))

    result = view.mails

    assert result == "sent-qs"
    assert queued_mails.calls == [
        ("filter", {"to_speakers": speaker_obj}),
        ("filter", {"state": speaker_views.QueuedMailStates.SENT}),
        ("distinct",),
        ("order_by", ("-sent",)),
    ]
