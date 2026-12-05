# U060 (AnswerViewSet.perform_create) — Bộ test Biên & Cận biên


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
@pytest.mark.parametrize('option_count', [0, 1], ids=['U060-BB-06', 'U060-BB-07'])
def test_answer_perform_create_choices(option_count, mocker):
    event = EventFactory()
    user = make_orga_user(event=event)
    q = QuestionFactory(event=event, variant=QuestionVariant.CHOICES, target=QuestionTarget.SUBMISSION)
    sub = SubmissionFactory(event=event)
    opts = [AnswerOptionFactory(question=q) for _ in range(option_count)]
    mock_save = mocker.patch("pretalx.api.views.question.save_answer")
    mock_save.return_value = SimpleNamespace(answer_string="", log_parent=sub)
    view = make_view(AnswerViewSet, make_api_request(event=event, user=user))
    ser = SimpleNamespace(validated_data={"question": q, "submission": sub, "options": opts})
    view.perform_create(ser)
    expected = opts[0] if opts else None
    mock_save.assert_called_once_with(question=q, value=expected, target_object=sub, existing=None)


@pytest.mark.django_db
@pytest.mark.xfail(
    reason="NGHI LỖI: CHOICES nhận nhiều option nhưng bỏ qua im lặng thay vì báo lỗi",
    strict=True,
)
def test_U060_BB_08(mocker):
    event = EventFactory()
    user = make_orga_user(event=event)
    q = QuestionFactory(event=event, variant=QuestionVariant.CHOICES, target=QuestionTarget.SUBMISSION)
    sub = SubmissionFactory(event=event)
    o1 = AnswerOptionFactory(question=q)
    o2 = AnswerOptionFactory(question=q)
    mock_save = mocker.patch("pretalx.api.views.question.save_answer")
    mock_save.return_value = SimpleNamespace(answer_string="", log_parent=sub)
    view = make_view(AnswerViewSet, make_api_request(event=event, user=user))
    ser = SimpleNamespace(validated_data={"question": q, "submission": sub, "options": [o1, o2]})
    with pytest.raises(exceptions.ValidationError):
        view.perform_create(ser)
