# U260 (QuestionViewSet.icon) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.db import transaction
from pretalx.api.views import question as question_views
from pretalx.submission.models import QuestionVariant


pytestmark = pytest.mark.unit

class _DummyAnswerOptionQuery:
    def __init__(self):
        self.filter_kwargs = None
        self.select_related_args = None
        self.prefetch_calls = []

    def filter(self, **kwargs):
        self.filter_kwargs = kwargs
        return self

    def select_related(self, *fields):
        self.select_related_args = fields
        return self

    def prefetch_related(self, *fields):
        self.prefetch_calls.append(fields)
        return self


@pytest.mark.parametrize(
    ("show_icon", "icon"),
    (
        (False, next(iter(question_views.PLATFORM_ICONS))),
        (True, "missing-icon"),
    ),
)
def test_question_icon_returns_404_when_hidden_or_unknown(
    monkeypatch, show_icon, icon
):
    view = question_views.QuestionViewSet()
    monkeypatch.setattr(
        view, "get_object", lambda: SimpleNamespace(show_icon=show_icon, icon=icon)
    )

    response = view.icon(SimpleNamespace())

    assert response.status_code == 404


def test_question_icon_returns_svg_for_known_icon(monkeypatch):
    icon_name = next(iter(question_views.PLATFORM_ICONS))
    view = question_views.QuestionViewSet()
    monkeypatch.setattr(
        view, "get_object", lambda: SimpleNamespace(show_icon=True, icon=icon_name)
    )

    response = view.icon(SimpleNamespace())

    assert response.status_code == 200
    assert response["Content-Type"] == "image/svg+xml"
    assert response.content.decode() == question_views.PLATFORM_ICONS[icon_name]
