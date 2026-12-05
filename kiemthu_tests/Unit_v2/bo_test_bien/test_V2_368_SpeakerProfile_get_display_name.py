from types import SimpleNamespace

from pretalx.person.models.profile import SpeakerProfile


def test_V2_368_BB_06_boundary_profile_name_len_0():
    profile = SimpleNamespace(name="", user=None)
    assert SpeakerProfile.get_display_name(profile, allow_empty=False) == "Unnamed speaker"


def test_V2_368_BB_07_near_boundary_profile_name_len_1():
    profile = SimpleNamespace(name="A", user=None)
    assert SpeakerProfile.get_display_name(profile, allow_empty=False) == "A"


def test_V2_368_BB_08_boundary_user_name_len_0():
    profile = SimpleNamespace(name="", user=SimpleNamespace(name=""))
    assert SpeakerProfile.get_display_name(profile, allow_empty=False) == "Unnamed speaker"


def test_V2_368_BB_09_near_boundary_user_name_len_1():
    profile = SimpleNamespace(name="", user=SimpleNamespace(name="B"))
    assert SpeakerProfile.get_display_name(profile, allow_empty=False) == "B"
