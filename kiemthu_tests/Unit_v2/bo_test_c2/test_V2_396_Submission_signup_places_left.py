from types import SimpleNamespace

from pretalx.submission.models.submission import Submission


def test_V2_396_C2_L726_true_capacity_is_none():
    """Phủ nhánh L726->L727 (Đúng): effective_signup_capacity là None."""
    sub = SimpleNamespace(effective_signup_capacity=None, confirmed_signup_count=0)
    assert Submission.signup_places_left.func(sub) is None


def test_V2_396_C2_L726_false_capacity_is_int():
    """Phủ nhánh L726->L728 (Sai): effective_signup_capacity là số nguyên."""
    sub_available = SimpleNamespace(
        effective_signup_capacity=5, confirmed_signup_count=2
    )
    sub_full = SimpleNamespace(effective_signup_capacity=5, confirmed_signup_count=8)

    assert Submission.signup_places_left.func(sub_available) == 3
    assert Submission.signup_places_left.func(sub_full) == 0
