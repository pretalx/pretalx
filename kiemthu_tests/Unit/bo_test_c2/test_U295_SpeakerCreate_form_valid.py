# U295 (SpeakerCreate.form_valid) — Bộ test Hộp trắng (C2)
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


def test_speaker_create_form_valid_without_speaker_data():
    view = SpeakerCreate()
    view.request = SimpleNamespace(
        event=SimpleNamespace(orga_urls=SimpleNamespace(speakers="/orga/speakers/")),
        user=SimpleNamespace(pk=1),
    )
    form = SimpleNamespace(has_speaker_data=False)

    response = view.form_valid(form)

    assert response.status_code == 302
    assert response.url == "/orga/speakers/"


def test_speaker_create_form_valid_creates_speaker_and_redirects(monkeypatch):
    view = SpeakerCreate()
    view.request = SimpleNamespace(
        event=SimpleNamespace(orga_urls=SimpleNamespace(speakers="/orga/speakers/")),
        user=SimpleNamespace(pk=1),
    )
    created_speaker = SimpleNamespace(
        orga_urls=SimpleNamespace(base="/orga/speakers/42/")
    )
    created_with = []
    form = SimpleNamespace(
        has_speaker_data=True,
        create_speaker=lambda *, user: (
            created_with.append(user),
            created_speaker,
        )[1],
    )
    success_calls = []
    monkeypatch.setattr(speaker_views.transaction, "atomic", lambda: nullcontext())
    monkeypatch.setattr(
        speaker_views.messages,
        "success",
        lambda request, message: success_calls.append((request, message)),
    )

    response = view.form_valid(form)

    assert created_with == [view.request.user]
    assert len(success_calls) == 1
    assert response.status_code == 302
    assert response.url == "/orga/speakers/42/"
