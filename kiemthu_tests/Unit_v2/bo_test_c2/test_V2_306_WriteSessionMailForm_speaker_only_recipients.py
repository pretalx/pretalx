# V2-306 (WriteSessionMailForm.speaker_only_recipients) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.mail.interfaces.forms.compose import WriteSessionMailForm

pytestmark = pytest.mark.unit


def _eval_prop(obj):
    return WriteSessionMailForm.speaker_only_recipients.fget(obj)


def test_V2_306_C2_branch_L144_true_no_cleaned_data():
    """Phủ nhánh L144->L145 (Đúng): cleaned_data là None."""
    obj = SimpleNamespace(cleaned_data=None, has_filters=False)
    assert _eval_prop(obj) is False


def test_V2_306_C2_branch_L144_true_no_speakers():
    """Phủ nhánh L144->L145 (Đúng): cleaned_data có nhưng speakers rỗng."""
    obj = SimpleNamespace(cleaned_data={"speakers": []}, has_filters=False)
    assert _eval_prop(obj) is False


def test_V2_306_C2_branch_L144_false_returns_true():
    """Phủ nhánh L144->L146 (Sai): chỉ có speakers, không có submissions/filters."""
    obj = SimpleNamespace(
        cleaned_data={"speakers": ["s1"], "submissions": []},
        has_filters=False,
    )
    assert _eval_prop(obj) is True


def test_V2_306_C2_branch_L144_false_returns_false_with_filters():
    """Phủ nhánh L144->L146 (Sai): có speakers nhưng has_filters=True."""
    obj = SimpleNamespace(
        cleaned_data={"speakers": ["s1"], "submissions": []},
        has_filters=True,
    )
    assert _eval_prop(obj) is False
