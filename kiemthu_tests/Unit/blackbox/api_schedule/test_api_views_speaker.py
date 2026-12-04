import pytest

from pretalx.api.views.speaker import SpeakerViewSet
from tests.factories import EventFactory, UserFactory
from tests.utils import make_api_request, make_orga_user, make_view


@pytest.mark.django_db
def test_U319_BB_01():
    event = EventFactory()
    user = make_orga_user(event=event)
    view = make_view(SpeakerViewSet, make_api_request(event=event, user=user))
    assert bool(view.can_change_submissions) is True


@pytest.mark.django_db
def test_U319_BB_02():
    event = EventFactory()
    view = make_view(SpeakerViewSet, make_api_request(event=event, user=UserFactory()))
    assert bool(view.can_change_submissions) is False


def test_U319_BB_03():
    view = make_view(SpeakerViewSet, make_api_request(event=None))
    assert not view.can_change_submissions


@pytest.mark.django_db
def test_U320_BB_01():
    event = EventFactory()
    user = make_orga_user(event=event)
    view = make_view(SpeakerViewSet, make_api_request(event=event, user=user))
    view.format_kwarg = None
    ctx = view.get_serializer_context()
    assert "questions" in ctx
    assert "submissions" in ctx
    assert ctx["public_tags"] is False
    assert ctx["public_resources"] is False


@pytest.mark.django_db
def test_U320_BB_02():
    event = EventFactory()
    view = make_view(SpeakerViewSet, make_api_request(event=event))
    view.format_kwarg = None
    ctx = view.get_serializer_context()
    assert ctx["public_tags"] is True
    assert ctx["public_resources"] is True


def test_U320_BB_03():
    view = make_view(SpeakerViewSet, make_api_request(event=None))
    view.format_kwarg = None
    ctx = view.get_serializer_context()
    for key in ("questions", "submissions", "public_tags", "public_resources"):
        assert key not in ctx
