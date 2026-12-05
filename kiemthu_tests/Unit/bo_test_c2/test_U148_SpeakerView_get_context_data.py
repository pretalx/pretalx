# U148 (SpeakerView.get_context_data) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.views.generic import TemplateView
from pretalx.agenda.views import speaker as speaker_views


pytestmark = pytest.mark.unit

def _answer(variant, *, show_icon=False):
    return SimpleNamespace(
        question=SimpleNamespace(variant=variant, show_icon=show_icon)
    )

def _make_speaker_view(
    monkeypatch,
    *,
    answers,
    avatar_url="",
    request_avatar=False,
    signed_up_codes=("TALK1",),
):
    view = speaker_views.SpeakerView()
    speaker = SimpleNamespace(avatar_url=avatar_url)
    event = SimpleNamespace(cfp=SimpleNamespace(request_avatar=request_avatar))
    user = SimpleNamespace(pk=42, has_perm=lambda *args: True)
    view.__dict__["speaker"] = speaker
    view.request = SimpleNamespace(event=event, user=user)

    monkeypatch.setattr(
        TemplateView,
        "get_context_data",
        lambda self, **kwargs: {"base": True, **kwargs},
    )
    monkeypatch.setattr(
        speaker_views,
        "public_answers_for_speaker",
        lambda spk: answers if spk is speaker else [],
    )
    monkeypatch.setattr(
        speaker_views,
        "signed_up_submission_codes",
        lambda ev, usr: signed_up_codes if ev is event and usr is user else (),
    )
    return view


def test_speaker_view_get_context_data_classifies_answers_and_sets_avatar(
    monkeypatch,
):
    icon_answer = _answer("string", show_icon=True)
    short_answer = _answer("string", show_icon=False)
    long_answer = _answer("text", show_icon=False)
    view = _make_speaker_view(
        monkeypatch,
        answers=[icon_answer, short_answer, long_answer],
        avatar_url="https://example.com/avatar.png",
        request_avatar=True,
        signed_up_codes=("ABC",),
    )

    ctx = view.get_context_data(extra="val")

    assert ctx["base"] is True
    assert ctx["extra"] == "val"
    assert ctx["icon_answers"] == [icon_answer]
    assert ctx["short_answers"] == [short_answer]
    assert ctx["long_answers"] == [long_answer]
    assert ctx["show_avatar"] is True
    assert ctx["show_sidebar"] is True
    assert ctx["signed_up_codes"] == ("ABC",)
