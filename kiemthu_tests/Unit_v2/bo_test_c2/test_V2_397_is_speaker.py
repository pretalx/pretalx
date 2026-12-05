from types import SimpleNamespace

from pretalx.submission.rules import is_speaker


def _make_submission(adding=False, speaker_user_ids=()):
    speakers = [SimpleNamespace(user_id=uid) for uid in speaker_user_ids]
    return SimpleNamespace(
        _state=SimpleNamespace(adding=adding),
        speakers=SimpleNamespace(all=lambda: speakers),
    )


def test_V2_397_C2_L69_true_guard_returns_false():
    """Phủ nhánh L69->L70 (Đúng): obj rỗng, hoặc adding=True, hoặc user.is_anonymous=True."""
    user = SimpleNamespace(pk=1, is_anonymous=False)
    anon = SimpleNamespace(pk=None, is_anonymous=True)

    assert is_speaker(user, None) is False
    assert is_speaker(user, SimpleNamespace(submission=None)) is False
    assert is_speaker(user, _make_submission(adding=True, speaker_user_ids=[1])) is False
    assert is_speaker(anon, _make_submission(adding=False, speaker_user_ids=[1])) is False


def test_V2_397_C2_L69_false_checks_speakers_loop():
    """Phủ nhánh L69->L71 (Sai): vòng lặp any() chạy 0, 1 và 2 phần tử."""
    user = SimpleNamespace(pk=5, is_anonymous=False)

    assert is_speaker(user, _make_submission(speaker_user_ids=[])) is False
    assert is_speaker(user, _make_submission(speaker_user_ids=[5])) is True
    assert is_speaker(user, _make_submission(speaker_user_ids=[3, 5])) is True
    assert is_speaker(user, _make_submission(speaker_user_ids=[3, 4])) is False
