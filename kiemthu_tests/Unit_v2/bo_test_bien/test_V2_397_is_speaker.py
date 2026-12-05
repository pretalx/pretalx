from types import SimpleNamespace

from pretalx.submission.rules import is_speaker


def _make_submission(speaker_user_ids):
    speakers = [SimpleNamespace(user_id=uid) for uid in speaker_user_ids]
    return SimpleNamespace(
        _state=SimpleNamespace(adding=False),
        speakers=SimpleNamespace(all=lambda: speakers),
    )


def test_V2_397_BB_07_boundary_zero_speakers():
    user = SimpleNamespace(pk=1, is_anonymous=False)
    obj = _make_submission([])
    assert is_speaker(user, obj) is False


def test_V2_397_BB_08_near_boundary_one_speaker_matches():
    user = SimpleNamespace(pk=1, is_anonymous=False)
    obj = _make_submission([1])
    assert is_speaker(user, obj) is True


def test_V2_397_BB_09_near_boundary_two_speakers_second_matches():
    user = SimpleNamespace(pk=2, is_anonymous=False)
    obj = _make_submission([1, 2])
    assert is_speaker(user, obj) is True
