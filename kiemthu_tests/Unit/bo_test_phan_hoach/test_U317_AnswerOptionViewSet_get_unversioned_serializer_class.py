# U317 (AnswerOptionViewSet.get_unversioned_serializer_class) — Bộ test Phân hoạch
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


@pytest.mark.parametrize(
    "action, expected",
    [("create", AnswerOptionCreateSerializer), ("list", AnswerOptionViewSet.serializer_class)],
    ids=["U317-BB-01", "U317-BB-02"],
)
def test_answer_option_serializer_class(action, expected):
    view = AnswerOptionViewSet()
    view.action = action
    assert view.get_unversioned_serializer_class() is expected
