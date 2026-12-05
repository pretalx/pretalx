# V2-090 (shred_speaker_profile) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.db import transaction

from pretalx.person.domain.profile import shred_speaker_profile

pytestmark = pytest.mark.unit


@pytest.fixture(autouse=True)
def _stub_atomic(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *args: None)


def _make_profile(*, is_managed=True, has_submissions=False, answers=None, picture=None):
    return SimpleNamespace(
        is_managed=is_managed,
        code="C2SPK",
        effective_email="c2@example.com",
        get_display_name=MagicMock(return_value="C2 Speaker"),
        event=SimpleNamespace(log_action=MagicMock()),
        submissions=SimpleNamespace(exists=MagicMock(return_value=has_submissions)),
        mails=SimpleNamespace(all=MagicMock(return_value=SimpleNamespace(delete=MagicMock()))),
        answers=SimpleNamespace(select_related=MagicMock(return_value=answers or [])),
        feedback=SimpleNamespace(all=MagicMock(return_value=SimpleNamespace(delete=MagicMock()))),
        logged_actions=MagicMock(return_value=SimpleNamespace(delete=MagicMock())),
        profile_picture=picture,
        delete=MagicMock(),
    )


def test_c2_L126_true_not_managed():
    """Phủ nhánh L126->L127 (Đúng)."""
    profile = _make_profile(is_managed=False)
    with pytest.raises(ValueError, match="Only managed"):
        shred_speaker_profile(profile)


def test_c2_L126_false_L128_true_has_submissions():
    """Phủ nhánh L126->L128 (Sai), L128->L129 (Đúng)."""
    profile = _make_profile(is_managed=True, has_submissions=True)
    with pytest.raises(ValueError, match="with submissions"):
        shred_speaker_profile(profile)


def test_c2_L128_false_L138_zero_L142_false():
    """Phủ nhánh L128->L131 (Sai), L138->L140 (0 lần lặp), L142->L145 (Sai)."""
    profile = _make_profile(is_managed=True, has_submissions=False, answers=[], picture=None)
    shred_speaker_profile(profile)
    profile.delete.assert_called_once()
    profile.event.log_action.assert_called_once()


def test_c2_L138_loop_two_L142_true():
    """Phủ nhánh L138->L139 (lặp 2 lần) và L142->L144 (Đúng)."""
    ans1 = SimpleNamespace(delete=MagicMock())
    ans2 = SimpleNamespace(delete=MagicMock())
    pic = SimpleNamespace(save=MagicMock())
    profile = _make_profile(is_managed=True, has_submissions=False, answers=[ans1, ans2], picture=pic)

    shred_speaker_profile(profile, user=SimpleNamespace(pk=1))

    ans1.delete.assert_called_once()
    ans2.delete.assert_called_once()
    pic.save.assert_called_once_with(update_fields=["updated"])
    profile.delete.assert_called_once()
