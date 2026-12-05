"""V2-260 (MultiChoiceFilter.get_widget) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.choices`, `self.with_counts`, `self.label` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-260 (MultiChoiceFilter.get_widget) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from pretalx.common.forms.fields import CountableOption
from pretalx.common.forms.widgets import (
    EnhancedSelectMultiple,
    SelectMultipleWithCount,
)
from pretalx.common.tables.filters import FilterChoice, MultiChoiceFilter


pytestmark = pytest.mark.unit


def _make_filter(with_counts, label, choices, colors=None):
    return SimpleNamespace(
        with_counts=with_counts,
        label=label,
        choices=choices,
        _colors=lambda: colors,
    )


def test_V2_260_BB_01():
    fake = _make_filter(
        with_counts=True,
        label="Track",
        choices=[FilterChoice("t1", "Main", count=5)],
        colors="color",
    )
    widget = MultiChoiceFilter.get_widget(fake)
    assert isinstance(widget, SelectMultipleWithCount)
    assert widget.attrs == {"title": "Track", "data-deferred": "true"}
    assert len(widget.choices) == 1
    val, opt = widget.choices[0]
    assert val == "t1"
    assert isinstance(opt, CountableOption)
    assert str(opt) == "Main"
    assert opt.count == 5


def test_V2_260_BB_02():
    fake = _make_filter(
        with_counts=True,
        label=None,
        choices=[FilterChoice("t2", "Other", count=None)],
    )
    widget = MultiChoiceFilter.get_widget(fake)
    assert isinstance(widget, SelectMultipleWithCount)
    assert widget.attrs == {"title": "", "data-deferred": "true"}
    assert widget.choices[0][1].count == 0


def test_V2_260_BB_03():
    fake = _make_filter(
        with_counts=False,
        label="State",
        choices=[FilterChoice("acc", "Accepted", count=3)],
    )
    widget = MultiChoiceFilter.get_widget(fake)
    assert isinstance(widget, EnhancedSelectMultiple)
    assert not isinstance(widget, SelectMultipleWithCount)
    assert widget.attrs == {"title": "State", "data-deferred": "true"}
    assert widget.choices == [("acc", "Accepted")]


def test_V2_260_BB_04():
    fake = _make_filter(with_counts=False, label="", choices=[])
    widget = MultiChoiceFilter.get_widget(fake)
    assert isinstance(widget, EnhancedSelectMultiple)
    assert widget.attrs == {"title": "", "data-deferred": "true"}
    assert widget.choices == []
