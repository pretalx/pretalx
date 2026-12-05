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


def test_V2_369_C2_branch_L244_true_not_adding_populates_data(monkeypatch):
    """Phủ nhánh L244→L245 (Đúng): self._state.adding=False."""
    monkeypatch.setattr(
        _PARENT_CLS,
        "get_instance_data",
        lambda self: {"base": 1, "invitation_token": "secret"},
    )
    profile = _make_profile(
        monkeypatch,
        adding=False,
        name="Speaker",
        email="s@example.com",
        user=SimpleNamespace(name="User", email="u@example.com"),
        profile_picture_id=1,
        profile_picture=SimpleNamespace(avatar=SimpleNamespace(name="pic.jpg")),
    )

    result = profile.get_instance_data()

    assert result == {
        "base": 1,
        "name": "Speaker",
        "email": "s@example.com",
        "user_email": "u@example.com",
        "profile_picture": "pic.jpg",
    }


def test_V2_369_C2_branch_L244_false_adding_skips_data(monkeypatch):
    """Phủ nhánh L244→L255 (Sai): self._state.adding=True."""
    monkeypatch.setattr(
        _PARENT_CLS,
        "get_instance_data",
        lambda self: {"base": 1, "invitation_token": "secret"},
    )
    profile = _make_profile(monkeypatch, adding=True)

    result = profile.get_instance_data()

    assert result == {"base": 1}
