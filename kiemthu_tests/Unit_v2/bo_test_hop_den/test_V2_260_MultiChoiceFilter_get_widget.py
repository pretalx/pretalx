"""V2-260 (MultiChoiceFilter.get_widget) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh (OFAT): số lựa chọn (self.choices), số đếm của lựa chọn (choice.count)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.with_counts, self.label, self._colors()
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.common.forms.fields import CountableOption
from pretalx.common.forms.widgets import (
    EnhancedSelectMultiple,
    SelectMultipleWithCount,
)
from pretalx.common.tables.filters import FilterChoice, MultiChoiceFilter
from pretalx.common.forms.widgets import SelectMultipleWithCount

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_filter_bva(with_counts, label, choices):
    return SimpleNamespace(
        with_counts=with_counts,
        label=label,
        choices=choices,
        _colors=lambda: None,
    )

def test_V2_260_BB_05():
    fake = _make_filter_bva(with_counts=True, label="Tags", choices=[])
    widget = MultiChoiceFilter.get_widget(fake)
    assert isinstance(widget, SelectMultipleWithCount)
    assert widget.choices == []

def test_V2_260_BB_06():
    fake = _make_filter_bva(
        with_counts=True,
        label="Tags",
        choices=[FilterChoice("a", "Alpha", count=0)],
    )
    widget = MultiChoiceFilter.get_widget(fake)
    assert len(widget.choices) == 1
    assert widget.choices[0][1].count == 0

def test_V2_260_BB_07():
    fake = _make_filter_bva(
        with_counts=True,
        label="Tags",
        choices=[FilterChoice("a", "Alpha", count=1)],
    )
    widget = MultiChoiceFilter.get_widget(fake)
    assert len(widget.choices) == 1
    assert widget.choices[0][1].count == 1

def test_V2_260_BB_08():
    fake = _make_filter_bva(
        with_counts=True,
        label="Tags",
        choices=[
            FilterChoice("a", "Alpha", count=5),
            FilterChoice("b", "Beta", count=5),
        ],
    )
    widget = MultiChoiceFilter.get_widget(fake)
    assert len(widget.choices) == 2
    assert widget.choices[0][1].count == 5
    assert widget.choices[1][1].count == 5
