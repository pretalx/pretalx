# V2-240 (ProfilePictureField.has_changed) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest

from pretalx.common.forms.fields import ProfilePictureField

pytestmark = pytest.mark.unit


def test_V2_240_C2_branch_L353_true_not_dict():
    """Nhánh L353→L354 (Đúng): not isinstance(data, dict) -> trả về False."""
    assert ProfilePictureField.has_changed(SimpleNamespace(), None, ["not-a-dict"]) is False


def test_V2_240_C2_branch_L353_false_dict_keep_and_change():
    """Nhánh L353→L355 (Sai): data là dict -> kiểm tra data.get('action', 'keep') != 'keep'."""
    assert ProfilePictureField.has_changed(SimpleNamespace(), None, {"action": "keep"}) is False
    assert ProfilePictureField.has_changed(SimpleNamespace(), None, {"action": "upload"}) is True
