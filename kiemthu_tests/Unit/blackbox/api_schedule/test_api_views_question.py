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
def test_U260_BB_01():
    event = EventFactory()
    q = QuestionFactory(event=event, variant=QuestionVariant.URL, icon="github", is_public=True)
    req = make_api_request(event=event, user=make_orga_user(event=event))
    view = make_view(QuestionViewSet, req, pk=q.pk)
    view.format_kwarg = None
    view.action, view.detail = "icon", True
    view.permission_classes = QuestionViewSet.icon.kwargs["permission_classes"]
    resp = view.icon(req, event=event.slug, pk=q.pk)
    assert resp.status_code == 200
    assert resp["Content-Type"] == "image/svg+xml"
    assert resp.content.decode() == PLATFORM_ICONS["github"]


@pytest.mark.django_db
@pytest.mark.parametrize(
    "icon, show_icon",
    [("github", False), (None, True), ("myspace", True)],
    ids=["U260-BB-02", "U260-BB-03", "U260-BB-04"],
)
def test_question_icon_404(icon, show_icon, mocker):
    event = EventFactory()
    q = QuestionFactory(event=event, icon=icon, is_public=True)
    mocker.patch.object(type(q), "show_icon", new_callable=mocker.PropertyMock, return_value=show_icon)
    req = make_api_request(event=event, user=make_orga_user(event=event))
    view = make_view(QuestionViewSet, req, pk=q.pk)
    mocker.patch.object(view, "get_object", return_value=q)
    resp = view.icon(req, event=event.slug, pk=q.pk)
    assert resp.status_code == 404
    assert resp.content == b""


@pytest.mark.django_db
def test_U260_BB_05():
    event = EventFactory()
    req = make_api_request(event=event, user=make_orga_user(event=event))
    view = make_view(QuestionViewSet, req, pk=999999)
    with pytest.raises(Http404):
        view.icon(req, event=event.slug, pk=999999)


@pytest.mark.django_db
def test_U316_BB_01():
    event = EventFactory()
    other = EventFactory()
    q_choice = QuestionFactory(event=event, variant=QuestionVariant.CHOICES)
    o1 = AnswerOptionFactory(question=q_choice)
    o2 = AnswerOptionFactory(question=q_choice)
    q_other = QuestionFactory(event=other, variant=QuestionVariant.CHOICES)
    AnswerOptionFactory(question=q_other)
    req = make_api_request(event=event, user=make_orga_user(event=event))
    qs = make_view(AnswerOptionViewSet, req).get_queryset()
    assert set(qs) == {o1, o2}


@pytest.mark.django_db
def test_U316_BB_02():
    event = EventFactory()
    q_multi = QuestionFactory(event=event, variant=QuestionVariant.MULTIPLE)
    o1 = AnswerOptionFactory(question=q_multi)
    req = make_api_request(
        event=event,
        user=make_orga_user(event=event),
        path="/?expand=question.tracks,question.submission_types",
    )
    qs = make_view(AnswerOptionViewSet, req).get_queryset()
    assert list(qs) == [o1]
    assert "question__tracks" in qs._prefetch_related_lookups
    assert "question__submission_types" in qs._prefetch_related_lookups


@pytest.mark.django_db
def test_U316_BB_03():
    event = EventFactory()
    q = QuestionFactory(event=event, variant=QuestionVariant.CHOICES, is_public=False)
    AnswerOptionFactory(question=q)
    req = make_api_request(event=event, user=UserFactory())
    assert make_view(AnswerOptionViewSet, req).get_queryset().count() == 0


@pytest.mark.django_db
def test_U316_BB_04():
    event = EventFactory()
    q_text = QuestionFactory(event=event, variant=QuestionVariant.TEXT)
    AnswerOptionFactory(question=q_text)
    req = make_api_request(event=event, user=make_orga_user(event=event))
    assert make_view(AnswerOptionViewSet, req).get_queryset().count() == 0


@pytest.mark.parametrize(
    "action, expected",
    [("create", AnswerOptionCreateSerializer), ("list", AnswerOptionViewSet.serializer_class)],
    ids=["U317-BB-01", "U317-BB-02"],
)
def test_answer_option_serializer_class(action, expected):
    view = AnswerOptionViewSet()
    view.action = action
    assert view.get_unversioned_serializer_class() is expected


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


@pytest.mark.django_db
@pytest.mark.parametrize("option_count", [0, 1], ids=["U060-BB-06", "U060-BB-07"])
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
