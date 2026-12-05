"""V2-399 (validate_speaker_on_talk) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): talk, speaker
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
