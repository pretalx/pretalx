# U260 (QuestionViewSet.icon) — Bộ test Phân hoạch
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
