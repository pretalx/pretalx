# U261 (RoomViewSet.get_unversioned_serializer_class) — Bộ test Phân hoạch
import pytest
from pretalx.api.serializers.room import RoomOrgaSerializer, RoomSerializer
from pretalx.api.views.room import RoomViewSet
from tests.factories import EventFactory, UserFactory
from tests.utils import make_api_request, make_orga_user, make_view


@pytest.mark.django_db
def test_U261_BB_01():
    event = EventFactory()
    req = make_api_request(event=event, user=UserFactory())
    req._request.method = "POST"
    view = make_view(RoomViewSet, req)
    assert view.get_unversioned_serializer_class() is RoomOrgaSerializer


@pytest.mark.django_db
def test_U261_BB_02():
    event = EventFactory()
    user = make_orga_user(event=event, can_change_event_settings=True)
    view = make_view(RoomViewSet, make_api_request(event=event, user=user))
    assert view.get_unversioned_serializer_class() is RoomOrgaSerializer


@pytest.mark.django_db
def test_U261_BB_03():
    event = EventFactory()
    view = make_view(RoomViewSet, make_api_request(event=event, user=UserFactory()))
    assert view.get_unversioned_serializer_class() is RoomSerializer
