# U319 (SpeakerViewSet.can_change_submissions) — Bộ test Hộp trắng (C2)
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
