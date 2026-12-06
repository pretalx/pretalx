"""V2-369 (SpeakerProfile.get_instance_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương:
    * Trạng thái bản ghi mới (self._state.adding)
    * Tên hồ sơ diễn giả (self.name)
    * Email hồ sơ diễn giả (self.email)
    * Tài khoản liên kết (self.user)
    * Mã ảnh đại diện (self.profile_picture_id)
    * Tệp ảnh đại diện (self.profile_picture.avatar)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.person.models.profile import SpeakerProfile

_PARENT_CLS = next(
    c for c in SpeakerProfile.__mro__ if "get_instance_data" in c.__dict__ and c is not SpeakerProfile
)

def _make_profile(monkeypatch, *, adding, name=None, email=None, user=None, profile_picture_id=None, profile_picture=None):
    monkeypatch.setattr(SpeakerProfile, "user", user)
    monkeypatch.setattr(SpeakerProfile, "profile_picture", profile_picture)
    obj = object.__new__(SpeakerProfile)
    obj._state = SimpleNamespace(adding=adding, fields_cache={})
    obj.name = name
    obj.email = email
    obj.profile_picture_id = profile_picture_id
    return obj

def test_V2_369_BB_01_adding_true_returns_super_without_token(monkeypatch):
    monkeypatch.setattr(
        _PARENT_CLS,
        "get_instance_data",
        lambda self: {"code": "ABC", "invitation_token": "tok"},
    )
    profile = _make_profile(monkeypatch, adding=True)

    result = profile.get_instance_data()

    assert result == {"code": "ABC"}

def test_V2_369_BB_02_adding_false_with_name_user_and_avatar(monkeypatch):
    monkeypatch.setattr(
        _PARENT_CLS,
        "get_instance_data",
        lambda self: {"code": "ABC", "invitation_token": "tok"},
    )
    profile = _make_profile(
        monkeypatch,
        adding=False,
        name="Alice",
        email="a@p.org",
        user=SimpleNamespace(name="U", email="u@p.org"),
        profile_picture_id=5,
        profile_picture=SimpleNamespace(avatar=SimpleNamespace(name="av.png")),
    )

    result = profile.get_instance_data()

    assert result == {
        "code": "ABC",
        "name": "Alice",
        "email": "a@p.org",
        "user_email": "u@p.org",
        "profile_picture": "av.png",
    }

def test_V2_369_BB_03_adding_false_fallback_user_name_and_no_picture_id(monkeypatch):
    monkeypatch.setattr(
        _PARENT_CLS,
        "get_instance_data",
        lambda self: {"code": "XYZ"},
    )
    profile = _make_profile(
        monkeypatch,
        adding=False,
        name="",
        email="e@p.org",
        user=SimpleNamespace(name="Bob", email="b@p.org"),
        profile_picture_id=None,
        profile_picture=None,
    )

    result = profile.get_instance_data()

    assert result == {
        "code": "XYZ",
        "name": "Bob",
        "email": "e@p.org",
        "user_email": "b@p.org",
        "profile_picture": None,
    }

def test_V2_369_BB_04_adding_false_no_user_and_empty_avatar(monkeypatch):
    monkeypatch.setattr(
        _PARENT_CLS,
        "get_instance_data",
        lambda self: {"code": "QWE"},
    )
    profile = _make_profile(
        monkeypatch,
        adding=False,
        name=None,
        email=None,
        user=None,
        profile_picture_id=3,
        profile_picture=SimpleNamespace(avatar=None),
    )

    result = profile.get_instance_data()

    assert result == {
        "code": "QWE",
        "name": None,
        "email": None,
        "user_email": None,
        "profile_picture": None,
    }
