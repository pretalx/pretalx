"""V2-122 (adopt_profile_picture) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `profile.profile_picture`, `user.profile_picture_id` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-122 (adopt_profile_picture) — Bộ test Phân hoạch
from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest

from pretalx.person.domain.profile import adopt_profile_picture

pytestmark = pytest.mark.unit


def _make_picture(user_id=None):
    return SimpleNamespace(user_id=user_id, user=None, save=MagicMock())


def _make_user(profile_picture_id=None):
    return SimpleNamespace(
        profile_picture_id=profile_picture_id,
        profile_picture=None,
        save=MagicMock(),
    )


def test_V2_122_BB_01():
    profile = SimpleNamespace(profile_picture=None)
    user = _make_user(profile_picture_id=None)
    assert adopt_profile_picture(profile, user) is None
    user.save.assert_not_called()


def test_V2_122_BB_02():
    picture = _make_picture(user_id=None)
    profile = SimpleNamespace(profile_picture=picture)
    user = _make_user(profile_picture_id=None)

    assert adopt_profile_picture(profile, user) is None
    assert picture.user is user
    picture.save.assert_called_once_with(update_fields=["user"])
    assert user.profile_picture is picture
    user.save.assert_called_once_with(update_fields=["profile_picture"])


def test_V2_122_BB_03():
    picture = _make_picture(user_id=None)
    profile = SimpleNamespace(profile_picture=picture)
    user = _make_user(profile_picture_id=99)

    adopt_profile_picture(profile, user)
    assert picture.user is user
    picture.save.assert_called_once_with(update_fields=["user"])
    user.save.assert_not_called()


def test_V2_122_BB_04():
    picture = _make_picture(user_id=7)
    profile = SimpleNamespace(profile_picture=picture)
    user = _make_user(profile_picture_id=None)

    adopt_profile_picture(profile, user)
    picture.save.assert_not_called()
    assert user.profile_picture is picture
    user.save.assert_called_once_with(update_fields=["profile_picture"])


def test_V2_122_BB_05():
    picture = _make_picture(user_id=7)
    profile = SimpleNamespace(profile_picture=picture)
    user = _make_user(profile_picture_id=99)

    adopt_profile_picture(profile, user)
    picture.save.assert_not_called()
    user.save.assert_not_called()
