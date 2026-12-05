from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.submission.models.cfp import CfP

ALL_ATTRS = ["headline", "text", "opening", "deadline", "settings", "fields"]


def _make_pair():
    target = SimpleNamespace(
        headline="old_h",
        text="old_t",
        opening="old_o",
        deadline="old_d",
        settings={"old": 1},
        fields={"old": 2},
        save=MagicMock(),
    )
    source = SimpleNamespace(
        headline="new_h",
        text="new_t",
        opening="new_o",
        deadline="new_d",
        settings={"new": 1},
        fields={"new": 2},
    )
    return target, source


def test_c2_skip_false_loop_multiple():
    """Phủ L155->L159 (Sai) và L159->L160 (lặp nhiều lần) + L159->L161 (thoát)."""
    target, source = _make_pair()
    CfP.copy_data_from(target, source, skip_attributes=None)
    for attr in ALL_ATTRS:
        assert getattr(target, attr) == getattr(source, attr)
    target.save.assert_called_once()


def test_c2_skip_true_loop_zero():
    """Phủ L155->L156 (Đúng) và L159->L161 (vòng lặp 0 lần)."""
    target, source = _make_pair()
    CfP.copy_data_from(target, source, skip_attributes=ALL_ATTRS)
    for attr in ALL_ATTRS:
        assert getattr(target, attr) != getattr(source, attr)
    target.save.assert_called_once()


def test_c2_skip_true_loop_once():
    """Phủ L155->L156 (Đúng) và L159->L160 (vòng lặp đúng 1 lần) -> L159->L161."""
    target, source = _make_pair()
    CfP.copy_data_from(target, source, skip_attributes=ALL_ATTRS[:-1])
    assert target.fields == source.fields
    assert target.headline == "old_h"
    target.save.assert_called_once()
