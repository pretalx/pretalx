# U126 (SpeakerSerializer.get_answers) — Bộ test Phân hoạch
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
def test_U126_BB_01():
    event = EventFactory()
    sp = SpeakerFactory(event=event)
    qa = QuestionFactory(event=event, target=QuestionTarget.SPEAKER, position=2)
    qb = QuestionFactory(event=event, target=QuestionTarget.SPEAKER, position=1)
    aa = AnswerFactory(question=qa, speaker=sp)
    ab = AnswerFactory(question=qb, speaker=sp)
    ser = SpeakerSerializer(context={"questions": [qa, qb]})
    assert ser.get_answers(sp) == [ab.pk, aa.pk]


@pytest.mark.django_db
def test_U126_BB_02(settings):
    settings.FETCH_MODE_RAISE = False
    event = EventFactory()
    sp = SpeakerFactory(event=event)
    qa = QuestionFactory(event=event, target=QuestionTarget.SPEAKER)
    aa = AnswerFactory(question=qa, speaker=sp, answer="Yes")
    req = make_api_request(event=event, path="/?expand=answers")
    ser = SpeakerSerializer(context={"request": req, "questions": [qa]})
    res = ser.get_answers(sp)
    assert len(res) == 1 and res[0]["id"] == aa.pk and res[0]["answer"] == "Yes"


@pytest.mark.django_db
def test_U126_BB_03():
    event = EventFactory()
    sp = SpeakerFactory(event=event)
    qa = QuestionFactory(event=event, target=QuestionTarget.SPEAKER)
    qc = QuestionFactory(event=event, target=QuestionTarget.SPEAKER)
    AnswerFactory(question=qc, speaker=sp)
    ser = SpeakerSerializer(context={"questions": [qa]})
    assert ser.get_answers(sp) == []


@pytest.mark.django_db
def test_U126_BB_04():
    event = EventFactory()
    sp = SpeakerFactory(event=event)
    q_sub = QuestionFactory(event=event, target=QuestionTarget.SUBMISSION)
    sub = SubmissionFactory(event=event)
    AnswerFactory(question=q_sub, submission=sub)
    ser = SpeakerSerializer(context={"questions": [q_sub]})
    assert ser.get_answers(sp) == []
