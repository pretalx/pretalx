from types import SimpleNamespace

import pytest

from pretalx.api.serializers.speaker import SpeakerOrgaSerializer, SpeakerSerializer
from pretalx.submission.models import QuestionTarget

pytestmark = pytest.mark.unit


def _speaker_obj(answers):
    return SimpleNamespace(answers=SimpleNamespace(all=lambda: list(answers)))


def test_speaker_serializer_get_answers_returns_empty_without_questions():
    serializer = SpeakerSerializer(context={})

    assert serializer.get_answers(_speaker_obj([])) == []


def test_speaker_serializer_get_answers_filters_sorts_and_returns_pks(monkeypatch):
    q_speaker_second = SimpleNamespace(
        pk=2, target=QuestionTarget.SPEAKER, position=20
    )
    q_speaker_first = SimpleNamespace(
        pk=1, target=QuestionTarget.SPEAKER, position=10
    )
    q_submission = SimpleNamespace(
        pk=3, target=QuestionTarget.SUBMISSION, position=1
    )
    answers = [
        SimpleNamespace(pk=102, question_id=2, question=q_speaker_second),
        SimpleNamespace(pk=103, question_id=3, question=q_submission),
        SimpleNamespace(pk=101, question_id=1, question=q_speaker_first),
    ]
    serializer = SpeakerSerializer(
        context={"questions": [q_speaker_second, q_speaker_first, q_submission]}
    )
    monkeypatch.setattr(serializer, "get_extra_flex_field", lambda name: None)

    assert serializer.get_answers(_speaker_obj(answers)) == [101, 102]


def test_speaker_serializer_get_answers_uses_expanded_serializer(monkeypatch):
    q_speaker = SimpleNamespace(pk=1, target=QuestionTarget.SPEAKER, position=1)
    answer = SimpleNamespace(pk=101, question_id=1, question=q_speaker)
    serializer = SpeakerSerializer(context={"questions": [q_speaker]})
    expanded = SimpleNamespace(
        to_representation=lambda items: [{"id": item.pk} for item in items]
    )
    monkeypatch.setattr(serializer, "get_extra_flex_field", lambda name: expanded)

    assert serializer.get_answers(_speaker_obj([answer])) == [{"id": 101}]


def test_speaker_orga_serializer_init_without_event_keeps_availabilities():
    serializer = SpeakerOrgaSerializer(context={})

    assert "availabilities" in serializer.fields
    assert serializer.fields["availabilities"].required is False


@pytest.mark.parametrize(
    ("request_availabilities", "require_availabilities", "expected_present", "expected_required"),
    (
        (False, False, False, None),
        (True, False, True, False),
        (True, True, True, True),
    ),
)
def test_speaker_orga_serializer_init_configures_cfp_fields(
    request_availabilities,
    require_availabilities,
    expected_present,
    expected_required,
):
    cfp = SimpleNamespace(
        request_avatar=False,
        require_avatar=False,
        request_availabilities=request_availabilities,
        require_availabilities=require_availabilities,
    )
    event = SimpleNamespace(cfp=cfp)

    serializer = SpeakerOrgaSerializer(
        context={
            "request": SimpleNamespace(
                event=event,
                query_params=SimpleNamespace(getlist=lambda *args: []),
            )
        }
    )

    assert ("availabilities" in serializer.fields) is expected_present
    if expected_present:
        assert serializer.fields["availabilities"].required is expected_required
