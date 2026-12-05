"""V2-197 (CfP.copy_data_from) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): skip_attributes
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): other_cfp
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from pretalx.submission.models.cfp import CfP

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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
