"""V2-397 (is_speaker) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `obj`, `user` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace

from pretalx.submission.rules import is_speaker


def _make_submission(adding=False, speaker_user_ids=()):
    speakers = [SimpleNamespace(user_id=uid) for uid in speaker_user_ids]
    return SimpleNamespace(
        _state=SimpleNamespace(adding=adding),
        speakers=SimpleNamespace(all=lambda: speakers),
    )


def test_V2_397_BB_01_obj_none():
    user = SimpleNamespace(pk=1, is_anonymous=False)
    assert is_speaker(user, None) is False


def test_V2_397_BB_02_obj_adding_true():
    user = SimpleNamespace(pk=1, is_anonymous=False)
    obj = _make_submission(adding=True, speaker_user_ids=[1])
    assert is_speaker(user, obj) is False


def test_V2_397_BB_03_user_anonymous():
    user = SimpleNamespace(pk=1, is_anonymous=True)
    obj = _make_submission(adding=False, speaker_user_ids=[1])
    assert is_speaker(user, obj) is False


def test_V2_397_BB_04_user_is_speaker():
    user = SimpleNamespace(pk=1, is_anonymous=False)
    obj = _make_submission(adding=False, speaker_user_ids=[1, 2])
    assert is_speaker(user, obj) is True


def test_V2_397_BB_05_user_is_not_speaker():
    user = SimpleNamespace(pk=1, is_anonymous=False)
    obj = _make_submission(adding=False, speaker_user_ids=[2])
    assert is_speaker(user, obj) is False


def test_V2_397_BB_06_wrapper_with_submission_attribute():
    user = SimpleNamespace(pk=7, is_anonymous=False)
    sub = _make_submission(adding=False, speaker_user_ids=[7])
    wrapper = SimpleNamespace(submission=sub)
    assert is_speaker(user, wrapper) is True
