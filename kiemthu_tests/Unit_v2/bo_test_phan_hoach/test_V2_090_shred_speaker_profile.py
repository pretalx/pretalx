"""V2-090 (shred_speaker_profile) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `profile.answers`, `profile.is_managed`, `profile.submissions.exists()`, `profile.profile_picture`, `user` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-090 (shred_speaker_profile) — Bộ test Hộp đen (Phân hoạch)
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
    answers = [] if answers is None else list(answers)
    mails_qs = SimpleNamespace(delete=MagicMock())
    feedback_qs = SimpleNamespace(delete=MagicMock())
    logged_qs = SimpleNamespace(delete=MagicMock())
    event = SimpleNamespace(log_action=MagicMock())
    profile = SimpleNamespace(
        is_managed=is_managed,
        code="SPK01",
        effective_email="speaker@example.com",
        get_display_name=MagicMock(return_value="Speaker One"),
        event=event,
        submissions=SimpleNamespace(exists=MagicMock(return_value=has_submissions)),
        mails=SimpleNamespace(all=MagicMock(return_value=mails_qs)),
        answers=SimpleNamespace(select_related=MagicMock(return_value=answers)),
        feedback=SimpleNamespace(all=MagicMock(return_value=feedback_qs)),
        logged_actions=MagicMock(return_value=logged_qs),
        profile_picture=picture,
        delete=MagicMock(),
    )
    return profile, mails_qs, feedback_qs, logged_qs


def test_V2_090_BB_01_not_managed_raises_value_error():
    profile, *_ = _make_profile(is_managed=False)

    with pytest.raises(ValueError, match="Only managed speaker profiles can be deleted this way."):
        shred_speaker_profile(profile)

    profile.delete.assert_not_called()


def test_V2_090_BB_02_with_submissions_raises_value_error():
    profile, *_ = _make_profile(is_managed=True, has_submissions=True)

    with pytest.raises(ValueError, match="Speaker profiles with submissions cannot be deleted."):
        shred_speaker_profile(profile)

    profile.delete.assert_not_called()


def test_V2_090_BB_03_managed_no_answers_no_picture_default_user():
    profile, mails_qs, feedback_qs, logged_qs = _make_profile(
        is_managed=True, has_submissions=False, answers=[], picture=None
    )

    result = shred_speaker_profile(profile)

    assert result is None
    mails_qs.delete.assert_called_once()
    feedback_qs.delete.assert_called_once()
    logged_qs.delete.assert_called_once()
    profile.delete.assert_called_once()
    profile.event.log_action.assert_called_once_with(
        "pretalx.speaker.delete",
        person=None,
        orga=True,
        data={"code": "SPK01", "name": "Speaker One", "email": "speaker@example.com"},
    )


def test_V2_090_BB_04_managed_with_answers_picture_and_user():
    ans1 = SimpleNamespace(delete=MagicMock())
    ans2 = SimpleNamespace(delete=MagicMock())
    picture = SimpleNamespace(save=MagicMock())
    actor = SimpleNamespace(pk=42)
    profile, mails_qs, feedback_qs, logged_qs = _make_profile(
        is_managed=True, has_submissions=False, answers=[ans1, ans2], picture=picture
    )

    shred_speaker_profile(profile, user=actor)

    ans1.delete.assert_called_once()
    ans2.delete.assert_called_once()
    picture.save.assert_called_once_with(update_fields=["updated"])
    mails_qs.delete.assert_called_once()
    feedback_qs.delete.assert_called_once()
    logged_qs.delete.assert_called_once()
    profile.delete.assert_called_once()
    profile.event.log_action.assert_called_once_with(
        "pretalx.speaker.delete",
        person=actor,
        orga=True,
        data={"code": "SPK01", "name": "Speaker One", "email": "speaker@example.com"},
    )
