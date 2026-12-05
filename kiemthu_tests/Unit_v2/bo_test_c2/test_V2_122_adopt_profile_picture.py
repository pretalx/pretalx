# V2-122 (adopt_profile_picture) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest

from pretalx.person.domain.profile import adopt_profile_picture

pytestmark = pytest.mark.unit


def test_c2_no_picture_early_return():
    """Phủ nhánh L151→L152 (Đúng)."""
    user = SimpleNamespace(profile_picture_id=None, save=MagicMock())
    profile = SimpleNamespace(profile_picture=None)
    assert adopt_profile_picture(profile, user) is None
    user.save.assert_not_called()


def test_c2_picture_unowned_and_user_without_picture():
    """Phủ nhánh L151→L153 (Sai), L153→L154 (Đúng), L156→L157 (Đúng)."""
    picture = SimpleNamespace(user_id=None, user=None, save=MagicMock())
    user = SimpleNamespace(
        profile_picture_id=None, profile_picture=None, save=MagicMock()
    )
    adopt_profile_picture(SimpleNamespace(profile_picture=picture), user)
    assert picture.user is user
    picture.save.assert_called_once_with(update_fields=["user"])
    assert user.profile_picture is picture
    user.save.assert_called_once_with(update_fields=["profile_picture"])


def test_c2_picture_owned_and_user_already_has_picture():
    """Phủ nhánh L151→L153 (Sai), L153→L156 (Sai), L156→thoát hàm (Sai)."""
    picture = SimpleNamespace(user_id=5, user="other", save=MagicMock())
    user = SimpleNamespace(
        profile_picture_id=12, profile_picture="existing", save=MagicMock()
    )
    adopt_profile_picture(SimpleNamespace(profile_picture=picture), user)
    assert picture.user == "other"
    picture.save.assert_not_called()
    assert user.profile_picture == "existing"
    user.save.assert_not_called()
