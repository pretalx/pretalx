"""V2-399 (validate_speaker_on_talk) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: talk, speaker (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-399 (validate_speaker_on_talk) — Bộ test Phân hoạch
from types import SimpleNamespace

import pytest
from django.core.exceptions import ValidationError

from pretalx.submission.validators.feedback import validate_speaker_on_talk


class _FakeSpeakerQuerySet:
    def __init__(self, speaker_pks):
        self._speaker_pks = set(speaker_pks)

    def filter(self, pk=None):
        return _FakeSpeakerQuerySet(
            {item for item in self._speaker_pks if item == pk}
        )

    def exists(self):
        return bool(self._speaker_pks)


def _make_talk(speaker_pks):
    return SimpleNamespace(speakers=_FakeSpeakerQuerySet(speaker_pks))


def _make_speaker(pk):
    return SimpleNamespace(pk=pk)


@pytest.mark.parametrize(
    ("talk", "speaker"),
    [
        (None, _make_speaker(10)),
        (_make_talk([10]), None),
        (None, None),
        (_make_talk([10, 20]), _make_speaker(10)),
    ],
    ids=["V2-399-BB-01", "V2-399-BB-02", "V2-399-BB-03", "V2-399-BB-04"],
)
def test_validate_speaker_on_talk_valid(talk, speaker):
    assert validate_speaker_on_talk(talk=talk, speaker=speaker) is None


def test_V2_399_BB_05_speaker_not_on_talk_raises_validation_error():
    talk = _make_talk([10])
    speaker = _make_speaker(99)

    with pytest.raises(ValidationError) as exc_info:
        validate_speaker_on_talk(talk=talk, speaker=speaker)

    assert exc_info.value.message_dict == {
        "speaker": ["This speaker is not a speaker of the given submission."]
    }
