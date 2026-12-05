# U319 (SpeakerViewSet.can_change_submissions) — Bộ test Phân hoạch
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
