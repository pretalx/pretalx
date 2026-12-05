"""V2-122 (adopt_profile_picture) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): profile.profile_picture, user.profile_picture_id
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
