# U383 (ProfilePictureMixin.avatar_url) — Bộ test Phân hoạch
import pytest
from django.conf import settings
from tests.factories import ProfilePictureFactory, UserFactory


@pytest.mark.django_db
def test_U383_BB_01():
    user = UserFactory()
    picture = ProfilePictureFactory(user=user, avatar="avatars/a.png")
    user.profile_picture = picture
    user.save()
    assert user.avatar_url == f"{settings.MEDIA_URL}avatars/a.png"


@pytest.mark.django_db
def test_U383_BB_02():
    user = UserFactory()
    assert user.profile_picture_id is None
    assert user.avatar_url is None
