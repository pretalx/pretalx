"""V2-397 (is_speaker) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): obj
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): user
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from pretalx.submission.rules import is_speaker

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_submission_bva(speaker_user_ids):
    speakers = [SimpleNamespace(user_id=uid) for uid in speaker_user_ids]
    return SimpleNamespace(
        _state=SimpleNamespace(adding=False),
        speakers=SimpleNamespace(all=lambda: speakers),
    )

def test_V2_397_BB_07_boundary_zero_speakers():
    user = SimpleNamespace(pk=1, is_anonymous=False)
    obj = _make_submission_bva([])
    assert is_speaker(user, obj) is False

def test_V2_397_BB_08_near_boundary_one_speaker_matches():
    user = SimpleNamespace(pk=1, is_anonymous=False)
    obj = _make_submission_bva([1])
    assert is_speaker(user, obj) is True

def test_V2_397_BB_09_near_boundary_two_speakers_second_matches():
    user = SimpleNamespace(pk=2, is_anonymous=False)
    obj = _make_submission_bva([1, 2])
    assert is_speaker(user, obj) is True
