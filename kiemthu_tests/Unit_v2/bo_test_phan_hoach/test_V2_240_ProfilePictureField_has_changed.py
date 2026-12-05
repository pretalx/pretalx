# V2-240 (ProfilePictureField.has_changed) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest

from pretalx.common.forms.fields import ProfilePictureField

pytestmark = pytest.mark.unit


def test_V2_240_BB_01_none_data_returns_false():
    assert ProfilePictureField.has_changed(SimpleNamespace(), "old.png", None) is False


def test_V2_240_BB_02_str_data_returns_false():
    assert ProfilePictureField.has_changed(SimpleNamespace(), "old.png", "upload") is False


def test_V2_240_BB_03_dict_action_keep_returns_false():
    assert ProfilePictureField.has_changed(SimpleNamespace(), "old.png", {"action": "keep"}) is False


def test_V2_240_BB_04_dict_missing_action_defaults_to_keep():
    assert ProfilePictureField.has_changed(SimpleNamespace(), "old.png", {}) is False


def test_V2_240_BB_05_dict_action_upload_returns_true():
    assert ProfilePictureField.has_changed(SimpleNamespace(), "old.png", {"action": "upload"}) is True


def test_V2_240_BB_06_dict_action_delete_returns_true():
    assert ProfilePictureField.has_changed(SimpleNamespace(), "old.png", {"action": "delete"}) is True
