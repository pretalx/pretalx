"""V2-306 (WriteSessionMailForm.speaker_only_recipients) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `cleaned_data["speakers"]`, `cleaned_data["submissions"]` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-306 (WriteSessionMailForm.speaker_only_recipients) — Bộ test Giá trị biên & Cận biên (BVA)
from types import SimpleNamespace

import pytest

from pretalx.mail.interfaces.forms.compose import WriteSessionMailForm

pytestmark = pytest.mark.unit


def _eval_prop(obj):
    return WriteSessionMailForm.speaker_only_recipients.fget(obj)


def test_V2_306_BB_06_boundary_zero_speakers():
    obj = SimpleNamespace(
        cleaned_data={"speakers": [], "submissions": []},
        has_filters=False,
    )
    assert _eval_prop(obj) is False


def test_V2_306_BB_07_near_boundary_one_speaker_zero_submissions():
    obj = SimpleNamespace(
        cleaned_data={"speakers": ["s1"], "submissions": []},
        has_filters=False,
    )
    assert _eval_prop(obj) is True


def test_V2_306_BB_08_near_boundary_one_speaker_one_submission():
    obj = SimpleNamespace(
        cleaned_data={"speakers": ["s1"], "submissions": ["sub1"]},
        has_filters=False,
    )
    assert _eval_prop(obj) is False
