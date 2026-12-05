# U261 (RoomViewSet.get_unversioned_serializer_class) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.api.views.room import RoomOrgaSerializer, RoomSerializer, RoomViewSet


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("method", "can_update", "expected"),
    (
        ("POST", False, RoomOrgaSerializer),
        ("GET", True, RoomOrgaSerializer),
        ("GET", False, RoomSerializer),
    ),
)
def test_room_get_unversioned_serializer_class(
    monkeypatch, method, can_update, expected
):
    view = RoomViewSet()
    view.request = SimpleNamespace(method=method)
    monkeypatch.setattr(view, "has_perm", lambda perm: perm == "update" and can_update)

    assert view.get_unversioned_serializer_class() is expected
