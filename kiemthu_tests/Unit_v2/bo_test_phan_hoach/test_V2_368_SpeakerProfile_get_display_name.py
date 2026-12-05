"""V2-368 (SpeakerProfile.get_display_name) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.name`, `self.user` / `self.user.name`, `allow_empty` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace

from pretalx.person.models.profile import SpeakerProfile


def test_V2_368_BB_01_profile_name_takes_precedence():
    profile = SimpleNamespace(name="Alice", user=SimpleNamespace(name="Bob"))
    assert SpeakerProfile.get_display_name(profile) == "Alice"


def test_V2_368_BB_02_fallback_to_user_name():
    profile = SimpleNamespace(name="", user=SimpleNamespace(name="Bob"))
    assert SpeakerProfile.get_display_name(profile) == "Bob"


def test_V2_368_BB_03_empty_name_with_allow_empty_true():
    profile = SimpleNamespace(name=None, user=None)
    assert SpeakerProfile.get_display_name(profile, allow_empty=True) == ""


def test_V2_368_BB_04_empty_profile_and_user_name_returns_unnamed():
    profile = SimpleNamespace(name="", user=SimpleNamespace(name=""))
    assert SpeakerProfile.get_display_name(profile, allow_empty=False) == "Unnamed speaker"


def test_V2_368_BB_05_none_name_and_none_user_returns_unnamed():
    profile = SimpleNamespace(name=None, user=None)
    assert SpeakerProfile.get_display_name(profile, allow_empty=False) == "Unnamed speaker"
