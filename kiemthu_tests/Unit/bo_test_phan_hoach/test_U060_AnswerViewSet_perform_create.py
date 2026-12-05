# U060 (AnswerViewSet.perform_create) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from django.http import Http404
from rest_framework import exceptions
from pretalx.api.serializers.question import AnswerOptionCreateSerializer
from pretalx.api.views.question import (
    AnswerOptionViewSet,
    AnswerViewSet,
    QuestionViewSet,
)
from pretalx.submission.icons import PLATFORM_ICONS
from pretalx.submission.models import QuestionTarget, QuestionVariant
from tests.factories import (
    AnswerFactory,
    AnswerOptionFactory,
    EventFactory,
    QuestionFactory,
    ReviewFactory,
    SpeakerFactory,
    SubmissionFactory,
    UserFactory,
)
from tests.utils import make_api_request, make_orga_user, make_view


@pytest.mark.django_db
def test_U060_BB_01(mocker):
    event = EventFactory()
    user = make_orga_user(event=event)
    q = QuestionFactory(event=event, variant=QuestionVariant.TEXT, target=QuestionTarget.SUBMISSION)
    sub = SubmissionFactory(event=event)
    mock_save = mocker.patch("pretalx.api.views.question.save_answer")
    mock_save.return_value = SimpleNamespace(answer_string="Hello", log_parent=sub)
    mock_log = mocker.patch.object(sub, "log_action")
    view = make_view(AnswerViewSet, make_api_request(event=event, user=user))
    ser = SimpleNamespace(validated_data={"question": q, "submission": sub, "answer": "Hello"})
    view.perform_create(ser)
    mock_save.assert_called_once_with(question=q, value="Hello", target_object=sub, existing=None)
    assert ser.instance is mock_save.return_value
    mock_log.assert_called_once_with(
        ".update", person=user, orga=True, old_data=None, new_data={f"question-{q.pk}": "Hello"}
    )


@pytest.mark.django_db
def test_U060_BB_02(mocker):
    event = EventFactory()
    user = make_orga_user(event=event)
    q = QuestionFactory(event=event, variant=QuestionVariant.MULTIPLE, target=QuestionTarget.SPEAKER)
    o1 = AnswerOptionFactory(question=q, answer="o1")
    o2 = AnswerOptionFactory(question=q, answer="o2")
    sp = SpeakerFactory(event=event)
    existing = AnswerFactory(question=q, speaker=sp, submission=None)
    existing.options.add(o1)
    mock_save = mocker.patch("pretalx.api.views.question.save_answer")
    mock_save.return_value = SimpleNamespace(answer_string="o1, o2", log_parent=sp)
    mock_log = mocker.patch.object(sp, "log_action")
    view = make_view(AnswerViewSet, make_api_request(event=event, user=user))
    ser = SimpleNamespace(validated_data={"question": q, "speaker": sp, "options": [o1, o2]})
    view.perform_create(ser)
    mock_save.assert_called_once_with(question=q, value=[o1, o2], target_object=sp, existing=existing)
    mock_log.assert_called_once_with(
        ".update",
        person=user,
        orga=True,
        old_data={f"question-{q.pk}": "o1"},
        new_data={f"question-{q.pk}": "o1, o2"},
    )


@pytest.mark.django_db
def test_U060_BB_03(mocker):
    event = EventFactory()
    user = make_orga_user(event=event)
    q = QuestionFactory(event=event, variant=QuestionVariant.CHOICES, target=QuestionTarget.REVIEWER)
    o1 = AnswerOptionFactory(question=q, answer="o1")
    rev = ReviewFactory(submission=SubmissionFactory(event=event))
    existing = AnswerFactory(question=q, review=rev, submission=None)
    existing.options.add(o1)
    mock_save = mocker.patch("pretalx.api.views.question.save_answer")
    mock_save.return_value = SimpleNamespace(answer_string="o1", log_parent=rev)
    mock_log = mocker.patch.object(rev, "log_action")
    view = make_view(AnswerViewSet, make_api_request(event=event, user=user))
    ser = SimpleNamespace(validated_data={"question": q, "review": rev, "options": [o1]})
    view.perform_create(ser)
    mock_save.assert_called_once_with(question=q, value=o1, target_object=rev, existing=existing)
    mock_log.assert_not_called()


@pytest.mark.django_db
def test_U060_BB_04(mocker):
    event = EventFactory()
    user = make_orga_user(event=event)
    q = QuestionFactory(event=event, variant=QuestionVariant.FILE, target=QuestionTarget.SUBMISSION)
    sub = SubmissionFactory(event=event)
    existing = AnswerFactory(question=q, submission=sub, answer="")
    f = SimpleUploadedFile("a.pdf", b"pdf")
    mock_save = mocker.patch("pretalx.api.views.question.save_answer")
    mock_save.return_value = SimpleNamespace(answer_string="a.pdf", log_parent=sub)
    mock_log = mocker.patch.object(sub, "log_action")
    view = make_view(AnswerViewSet, make_api_request(event=event, user=user))
    ser = SimpleNamespace(validated_data={"question": q, "submission": sub, "answer_file": f, "answer": "x"})
    view.perform_create(ser)
    mock_save.assert_called_once_with(question=q, value=f, target_object=sub, existing=existing)
    mock_log.assert_called_once_with(
        ".update", person=user, orga=True, old_data=None, new_data={f"question-{q.pk}": "a.pdf"}
    )


@pytest.mark.django_db
def test_U060_BB_05(mocker):
    event = EventFactory()
    user = make_orga_user(event=event)
    q = QuestionFactory(event=event, variant=QuestionVariant.FILE, target=QuestionTarget.SUBMISSION)
    sub = SubmissionFactory(event=event)
    mock_save = mocker.patch("pretalx.api.views.question.save_answer")
    mock_save.return_value = SimpleNamespace(answer_string="x", log_parent=sub)
    view = make_view(AnswerViewSet, make_api_request(event=event, user=user))
    ser = SimpleNamespace(validated_data={"question": q, "submission": sub, "answer_file": None, "answer": "x"})
    view.perform_create(ser)
    mock_save.assert_called_once_with(question=q, value="x", target_object=sub, existing=None)
