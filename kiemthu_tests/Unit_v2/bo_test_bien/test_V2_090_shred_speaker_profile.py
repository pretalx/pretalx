"""V2-090 (shred_speaker_profile) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `profile.answers` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-090 (shred_speaker_profile) — Bộ test Giá trị biên & Cận biên (BVA)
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


def _make_profile(answers):
    return SimpleNamespace(
        is_managed=True,
        code="SPK02",
        effective_email="s2@example.com",
        get_display_name=MagicMock(return_value="Speaker Two"),
        event=SimpleNamespace(log_action=MagicMock()),
        submissions=SimpleNamespace(exists=MagicMock(return_value=False)),
        mails=SimpleNamespace(all=MagicMock(return_value=SimpleNamespace(delete=MagicMock()))),
        answers=SimpleNamespace(select_related=MagicMock(return_value=answers)),
        feedback=SimpleNamespace(all=MagicMock(return_value=SimpleNamespace(delete=MagicMock()))),
        logged_actions=MagicMock(return_value=SimpleNamespace(delete=MagicMock())),
        profile_picture=None,
        delete=MagicMock(),
    )


def test_V2_090_BB_05_answers_boundary_zero():
    profile = _make_profile([])
    shred_speaker_profile(profile)
    profile.delete.assert_called_once()
    profile.event.log_action.assert_called_once()


def test_V2_090_BB_06_answers_near_boundary_one():
    ans1 = SimpleNamespace(delete=MagicMock())
    profile = _make_profile([ans1])
    shred_speaker_profile(profile)
    ans1.delete.assert_called_once()
    profile.delete.assert_called_once()


def test_V2_090_BB_07_answers_near_boundary_two():
    ans1 = SimpleNamespace(delete=MagicMock())
    ans2 = SimpleNamespace(delete=MagicMock())
    profile = _make_profile([ans1, ans2])
    shred_speaker_profile(profile)
    ans1.delete.assert_called_once()
    ans2.delete.assert_called_once()
    profile.delete.assert_called_once()
