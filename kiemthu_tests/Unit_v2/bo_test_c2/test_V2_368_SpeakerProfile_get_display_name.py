from types import SimpleNamespace

from pretalx.person.models.profile import SpeakerProfile


def test_V2_368_C2_branch_L169_true_with_name_or_allow_empty():
    """Phủ nhánh L169→L170 (Đúng): có tên (profile/user) hoặc allow_empty=True."""
    p_name = SimpleNamespace(name="Alice", user=None)
    assert SpeakerProfile.get_display_name(p_name) == "Alice"

    p_user = SimpleNamespace(name=None, user=SimpleNamespace(name="Bob"))
    assert SpeakerProfile.get_display_name(p_user) == "Bob"

    p_empty = SimpleNamespace(name="", user=None)
    assert SpeakerProfile.get_display_name(p_empty, allow_empty=True) == ""


def test_V2_368_C2_branch_L169_false_returns_unnamed_speaker():
    """Phủ nhánh L169→L171 (Sai): không có tên và allow_empty=False."""
    profile = SimpleNamespace(name="", user=None)
    assert SpeakerProfile.get_display_name(profile, allow_empty=False) == "Unnamed speaker"
