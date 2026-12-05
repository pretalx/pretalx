"""V2-197 (CfP.copy_data_from) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `skip_attributes`, `other_cfp` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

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


def test_V2_197_BB_01_copy_all_when_skip_none():
    target, source = _make_pair()
    result = CfP.copy_data_from(target, source, skip_attributes=None)
    assert result is None
    for attr in ALL_ATTRS:
        assert getattr(target, attr) == getattr(source, attr)
    target.save.assert_called_once()


def test_V2_197_BB_02_skip_partial_attributes():
    target, source = _make_pair()
    CfP.copy_data_from(target, source, skip_attributes=["deadline", "settings"])
    assert target.deadline == "old_d"
    assert target.settings == {"old": 1}
    for attr in ["headline", "text", "opening", "fields"]:
        assert getattr(target, attr) == getattr(source, attr)
    target.save.assert_called_once()


def test_V2_197_BB_03_skip_all_clonable_attributes():
    target, source = _make_pair()
    CfP.copy_data_from(target, source, skip_attributes=ALL_ATTRS)
    assert target.headline == "old_h"
    assert target.text == "old_t"
    assert target.opening == "old_o"
    assert target.deadline == "old_d"
    assert target.settings == {"old": 1}
    assert target.fields == {"old": 2}
    target.save.assert_called_once()


def test_V2_197_BB_04_skip_unknown_attribute_copies_all():
    target, source = _make_pair()
    CfP.copy_data_from(target, source, skip_attributes=["nonexistent"])
    for attr in ALL_ATTRS:
        assert getattr(target, attr) == getattr(source, attr)
    target.save.assert_called_once()


def test_V2_197_BB_05_missing_attribute_raises():
    target, _ = _make_pair()
    incomplete_source = SimpleNamespace(
        headline="new_h",
        text="new_t",
        opening="new_o",
        deadline="new_d",
        settings={"new": 1},
    )
    with pytest.raises(AttributeError):
        CfP.copy_data_from(target, incomplete_source)
    target.save.assert_not_called()
