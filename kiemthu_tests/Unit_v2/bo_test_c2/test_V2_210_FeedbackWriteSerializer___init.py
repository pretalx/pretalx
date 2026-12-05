# U314 (FeedbackWriteSerializer.__init__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.api.serializers.feedback import FeedbackWriteSerializer


pytestmark = pytest.mark.unit


def test_feedback_write_serializer_init_without_event_keeps_empty_querysets():
    serializer = FeedbackWriteSerializer()

    assert list(serializer.fields["submission"].queryset) == []
    assert list(serializer.fields["speaker"].queryset) == []


def test_feedback_write_serializer_init_with_event_sets_querysets():
    talks_qs = ["talk-1"]
    speakers_qs = ["speaker-1"]
    event = SimpleNamespace(talks=talks_qs, speakers=speakers_qs)

    serializer = FeedbackWriteSerializer(
        context={
            "request": SimpleNamespace(
                event=event,
                query_params=SimpleNamespace(getlist=lambda *args: []),
            )
        }
    )

    assert serializer.fields["submission"].queryset is talks_qs
    assert serializer.fields["speaker"].queryset is speakers_qs
