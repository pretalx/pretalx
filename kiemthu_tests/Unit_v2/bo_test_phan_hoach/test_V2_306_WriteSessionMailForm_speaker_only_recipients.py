"""V2-306 (WriteSessionMailForm.speaker_only_recipients) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `cleaned_data["speakers"]`, `cleaned_data["submissions"]`, `self.cleaned_data`, `self.has_filters` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-306 (WriteSessionMailForm.speaker_only_recipients) — Bộ test Phân hoạch (Equivalence Partitioning)
from types import SimpleNamespace

import pytest

from pretalx.mail.interfaces.forms.compose import WriteSessionMailForm

pytestmark = pytest.mark.unit


def _eval_prop(obj):
    return WriteSessionMailForm.speaker_only_recipients.fget(obj)


def test_V2_306_BB_01_missing_cleaned_data():
    obj = SimpleNamespace(has_filters=False)
    assert _eval_prop(obj) is False


def test_V2_306_BB_02_empty_speakers():
    obj = SimpleNamespace(
        cleaned_data={"speakers": [], "submissions": []},
        has_filters=False,
    )
    assert _eval_prop(obj) is False


def test_V2_306_BB_03_speakers_only_without_submissions_or_filters():
    obj = SimpleNamespace(
        cleaned_data={"speakers": ["s1"], "submissions": []},
        has_filters=False,
    )
    assert _eval_prop(obj) is True


def test_V2_306_BB_04_speakers_and_submissions():
    obj = SimpleNamespace(
        cleaned_data={"speakers": ["s1"], "submissions": ["sub1"]},
        has_filters=False,
    )
    assert _eval_prop(obj) is False


def test_V2_306_BB_05_speakers_and_has_filters():
    obj = SimpleNamespace(
        cleaned_data={"speakers": ["s1"], "submissions": []},
        has_filters=True,
    )
    assert _eval_prop(obj) is False
