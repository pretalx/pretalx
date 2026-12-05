"""V2-091 (User.get_speaker) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `self._speakers` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-091 (User.get_speaker) — Bộ test Giá trị biên & Cận biên (BVA)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.person.models.user import User

pytestmark = pytest.mark.unit


def _make_user(speakers, db_spk):
    get_mock = MagicMock(return_value=db_spk)
    return (
        SimpleNamespace(
            name="Bob",
            speaker_cache={},
            _speakers=speakers,
            profiles=SimpleNamespace(select_related=MagicMock(return_value=SimpleNamespace(get=get_mock))),
        ),
        get_mock,
    )


def test_V2_091_BB_07_speakers_len_0_skips_prefetch():
    db_spk = SimpleNamespace(pk=100)
    user, get_mock = _make_user([], db_spk)
    event = SimpleNamespace(pk=10)

    result = User.get_speaker(user, event)

    assert result is db_spk
    get_mock.assert_called_once_with(event=event)


def test_V2_091_BB_08_speakers_len_1_uses_prefetch():
    prefetched = SimpleNamespace(event_id=10)
    db_spk = SimpleNamespace(pk=100)
    user, get_mock = _make_user([prefetched], db_spk)
    event = SimpleNamespace(pk=10)

    result = User.get_speaker(user, event)

    assert result is prefetched
    assert user.speaker_cache[10] is prefetched
    get_mock.assert_not_called()


def test_V2_091_BB_09_speakers_len_2_skips_prefetch():
    db_spk = SimpleNamespace(pk=100)
    user, get_mock = _make_user(
        [SimpleNamespace(event_id=10), SimpleNamespace(event_id=11)], db_spk
    )
    event = SimpleNamespace(pk=10)

    result = User.get_speaker(user, event)

    assert result is db_spk
    get_mock.assert_called_once_with(event=event)
