# U126 (SpeakerSerializer.get_answers) — Bộ test Biên & Cận biên


import pytest


from pretalx.api.serializers.speaker import SpeakerOrgaSerializer, SpeakerSerializer


from pretalx.submission.models import QuestionTarget


from tests.factories import (
    AnswerFactory,
    EventFactory,
    QuestionFactory,
    SpeakerFactory,
    SubmissionFactory,
)


from tests.utils import make_api_request


def _vis(event, **fields):
    for name, visibility in fields.items():
        event.cfp.fields[name] = {"visibility": visibility}
    event.cfp.save()


@pytest.mark.django_db
def test_U126_BB_05():
    event = EventFactory()
    sp = SpeakerFactory(event=event)
    qa = QuestionFactory(event=event, target=QuestionTarget.SPEAKER)
    AnswerFactory(question=qa, speaker=sp)
    ser = SpeakerSerializer(context={})
    assert ser.get_answers(sp) == []


@pytest.mark.django_db
def test_U126_BB_06():
    event = EventFactory()
    sp = SpeakerFactory(event=event)
    qa = QuestionFactory(event=event, target=QuestionTarget.SPEAKER)
    ser = SpeakerSerializer(context={"questions": [qa]})
    assert ser.get_answers(sp) == []


@pytest.mark.django_db
def test_U126_BB_07():
    event = EventFactory()
    sp = SpeakerFactory(event=event)
    qa = QuestionFactory(event=event, target=QuestionTarget.SPEAKER, position=1)
    aa = AnswerFactory(question=qa, speaker=sp)
    ser = SpeakerSerializer(context={"questions": [qa]})
    assert ser.get_answers(sp) == [aa.pk]
