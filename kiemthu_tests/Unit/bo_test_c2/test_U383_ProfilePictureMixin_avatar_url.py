# U383 (ProfilePictureMixin.avatar_url) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.person.models.picture import ProfilePictureMixin


pytestmark = pytest.mark.unit

class _DummySubject(ProfilePictureMixin):
    def __init__(self, profile_picture_id, profile_picture=None):
        self.profile_picture_id = profile_picture_id
        self.profile_picture = profile_picture


def test_avatar_url_returns_picture_url_when_present():
    subject = _DummySubject(
        profile_picture_id=7,
        profile_picture=SimpleNamespace(avatar_url="/media/avatars/7.png"),
    )

    assert subject.avatar_url == "/media/avatars/7.png"


def test_avatar_url_returns_none_without_profile_picture():
    subject = _DummySubject(profile_picture_id=None)

    assert subject.avatar_url is None
