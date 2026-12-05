"""V2-189 · UserEventPreferences.clear — Bộ test Hộp trắng C2 (100% nhánh CFG)."""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.person.models.preferences import UserEventPreferences


def test_V2_189_C2_01_dict_parent_and_commit_true():
    # Phủ L119->L120 (Đúng) và L122->L123 (Đúng)
    parent = {"a": 1}
    prefs = SimpleNamespace(
        _retrieve_parent=MagicMock(return_value=(parent, "a")),
        save=MagicMock(),
    )
    assert UserEventPreferences.clear(prefs, "a", commit=True) is None
    assert parent == {}
    prefs.save.assert_called_once_with()


def test_V2_189_C2_02_non_dict_parent_and_commit_false():
    # Phủ L119->L122 (Sai) và L122->thoát hàm (Sai)
    prefs = SimpleNamespace(
        _retrieve_parent=MagicMock(return_value=(None, "a")),
        save=MagicMock(),
    )
    assert UserEventPreferences.clear(prefs, "a", commit=False) is None
    prefs.save.assert_not_called()
