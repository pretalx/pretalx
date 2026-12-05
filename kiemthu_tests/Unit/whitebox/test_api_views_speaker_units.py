from types import SimpleNamespace

import pytest

from pretalx.api.views import speaker as speaker_views

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("has_event", "perm_result", "expected"),
    (
        (False, True, None),
        (True, True, True),
        (True, False, False),
    ),
)
def test_speaker_can_change_submissions(monkeypatch, has_event, perm_result, expected):
    view = speaker_views.SpeakerViewSet()
    event = SimpleNamespace(slug="ev") if has_event else None
    monkeypatch.setattr(
        speaker_views.SpeakerViewSet, "event", property(lambda self: event)
    )
    view.request = SimpleNamespace(
        user=SimpleNamespace(
            has_perm=lambda perm, ev: perm == "submission.orga_update_submission"
            and ev is event
            and perm_result
        )
    )

    assert view.can_change_submissions == expected


def test_speaker_get_serializer_context_without_event(monkeypatch):
    view = speaker_views.SpeakerViewSet()
    monkeypatch.setattr(
        speaker_views.SpeakerViewSet, "event", property(lambda self: None)
    )
    monkeypatch.setattr(
        speaker_views.PretalxViewSetMixin,
        "get_serializer_context",
        lambda self: {"base": True},
    )

    assert view.get_serializer_context() == {"base": True}


@pytest.mark.parametrize("is_orga", (True, False))
def test_speaker_get_serializer_context_with_event(monkeypatch, is_orga):
    view = speaker_views.SpeakerViewSet()
    event = SimpleNamespace(slug="ev")
    user = SimpleNamespace(
        has_perm=lambda perm, ev: perm == "submission.orga_list_submission"
        and ev is event
        and is_orga
    )
    view.request = SimpleNamespace(user=user)
    monkeypatch.setattr(
        speaker_views.SpeakerViewSet, "event", property(lambda self: event)
    )
    monkeypatch.setattr(
        speaker_views.SpeakerViewSet,
        "submissions_for_user",
        property(lambda self: ["sub1"]),
    )
    monkeypatch.setattr(
        speaker_views.PretalxViewSetMixin,
        "get_serializer_context",
        lambda self: {"base": True},
    )
    monkeypatch.setattr(
        speaker_views, "questions_for_user", lambda ev, usr: ["q1"]
    )

    result = view.get_serializer_context()

    assert result == {
        "base": True,
        "questions": ["q1"],
        "submissions": ["sub1"],
        "public_tags": not is_orga,
        "public_resources": not is_orga,
    }
