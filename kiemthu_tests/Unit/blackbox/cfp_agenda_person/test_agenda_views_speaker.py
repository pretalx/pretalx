import pytest

from pretalx.agenda.views.speaker import SpeakerView
from pretalx.person.models.picture import ProfilePicture
from pretalx.submission.enums import QuestionVariant
from tests.factories import (
    AnswerFactory,
    EventFactory,
    QuestionFactory,
    SpeakerFactory,
    SubmissionFactory,
)
from tests.utils import make_request, make_view


def _setup_speaker(mocker, event, *, with_avatar=False, request_avatar=True):
    mocker.patch.object(
        type(event.cfp),
        "request_avatar",
        new_callable=mocker.PropertyMock,
        return_value=request_avatar,
    )
    profile = SpeakerFactory(event=event)
    if with_avatar:
        pic = ProfilePicture.objects.create(user=profile.user, avatar="avatars/a.png")
        profile.profile_picture = pic
        profile.save()
    SubmissionFactory(event=event).speakers.add(profile)
    return profile


@pytest.mark.django_db
def test_U148_BB_01(mocker):
    event = EventFactory()
    profile = _setup_speaker(mocker, event, with_avatar=True, request_avatar=True)
    q = QuestionFactory(
        event=event, target="speaker", variant=QuestionVariant.STRING, is_public=True
    )
    ans = AnswerFactory(question=q, speaker=profile)
    view = make_view(SpeakerView, make_request(event), code=profile.code)
    ctx = view.get_context_data()
    assert ctx["short_answers"] == [ans]
    assert ctx["icon_answers"] == []
    assert ctx["long_answers"] == []
    assert profile.avatar_url and ctx["show_avatar"]  # SAI_BANG_A: trả True (vế phải của and)
    assert ctx["show_sidebar"]


@pytest.mark.django_db
def test_U148_BB_02(mocker):
    event = EventFactory()
    profile = _setup_speaker(mocker, event, with_avatar=False, request_avatar=False)
    q = QuestionFactory(
        event=event, target="speaker", variant=QuestionVariant.URL, icon="github", is_public=True
    )
    ans = AnswerFactory(question=q, speaker=profile)
    view = make_view(SpeakerView, make_request(event), code=profile.code)
    ctx = view.get_context_data()
    assert ctx["icon_answers"] == [ans]
    assert ctx["short_answers"] == []
    assert ctx["long_answers"] == []
    assert not ctx["show_avatar"]
    assert ctx["show_sidebar"] == 1


@pytest.mark.django_db
def test_U148_BB_03(mocker):
    event = EventFactory()
    profile = _setup_speaker(mocker, event, with_avatar=False, request_avatar=True)
    q = QuestionFactory(
        event=event, target="speaker", variant=QuestionVariant.TEXT, is_public=True
    )
    ans = AnswerFactory(question=q, speaker=profile)
    view = make_view(SpeakerView, make_request(event), code=profile.code)
    ctx = view.get_context_data()
    assert ctx["long_answers"] == [ans]
    assert ctx["short_answers"] == []
    assert ctx["icon_answers"] == []
    assert not ctx["show_avatar"]
    assert not ctx["show_sidebar"]


@pytest.mark.django_db
def test_U148_BB_04(mocker):
    event = EventFactory()
    profile = _setup_speaker(mocker, event, with_avatar=True, request_avatar=False)
    view = make_view(SpeakerView, make_request(event), code=profile.code)
    ctx = view.get_context_data()
    assert ctx["short_answers"] == []
    assert ctx["long_answers"] == []
    assert ctx["icon_answers"] == []
    assert ctx["show_avatar"] is False
    assert not ctx["show_sidebar"]


@pytest.mark.django_db
def test_U148_BB_05(mocker):
    event = EventFactory()
    profile = _setup_speaker(mocker, event, with_avatar=False, request_avatar=True)
    view = make_view(SpeakerView, make_request(event), code=profile.code)
    ctx = view.get_context_data()
    assert ctx["short_answers"] == []
    assert ctx["long_answers"] == []
    assert ctx["icon_answers"] == []
    assert not ctx["show_avatar"]
    assert not ctx["show_sidebar"]


@pytest.mark.django_db
def test_U148_BB_06(mocker):
    event = EventFactory()
    profile = _setup_speaker(mocker, event, with_avatar=False, request_avatar=True)
    q = QuestionFactory(
        event=event, target="speaker", variant=QuestionVariant.STRING, is_public=True
    )
    ans = AnswerFactory(question=q, speaker=profile)
    view = make_view(SpeakerView, make_request(event), code=profile.code)
    ctx = view.get_context_data()
    assert ctx["short_answers"] == [ans]
    assert ctx["show_sidebar"] == 1
