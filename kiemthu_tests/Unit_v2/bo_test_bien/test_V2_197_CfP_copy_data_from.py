"""V2-197 (CfP.copy_data_from) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `skip_attributes` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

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


def test_V2_197_BB_06_boundary_skip_zero():
    target, source = _make_pair()
    CfP.copy_data_from(target, source, skip_attributes=[])
    for attr in ALL_ATTRS:
        assert getattr(target, attr) == getattr(source, attr)
    target.save.assert_called_once()


def test_V2_197_BB_07_near_boundary_skip_one():
    target, source = _make_pair()
    CfP.copy_data_from(target, source, skip_attributes=["headline"])
    assert target.headline == "old_h"
    for attr in ALL_ATTRS[1:]:
        assert getattr(target, attr) == getattr(source, attr)
    target.save.assert_called_once()


def test_V2_197_BB_08_near_boundary_skip_five_leaves_one():
    target, source = _make_pair()
    CfP.copy_data_from(target, source, skip_attributes=ALL_ATTRS[:-1])
    for attr in ALL_ATTRS[:-1]:
        assert getattr(target, attr) != getattr(source, attr)
    assert target.fields == source.fields
    target.save.assert_called_once()


def test_V2_197_BB_09_boundary_skip_all_six():
    target, source = _make_pair()
    CfP.copy_data_from(target, source, skip_attributes=ALL_ATTRS)
    for attr in ALL_ATTRS:
        assert getattr(target, attr) != getattr(source, attr)
    target.save.assert_called_once()
