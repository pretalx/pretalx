"""V2-260 (MultiChoiceFilter.get_widget) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `self.choices` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-260 (MultiChoiceFilter.get_widget) — Bộ test Biên & Cận biên
from types import SimpleNamespace
import pytest
from pretalx.common.forms.widgets import SelectMultipleWithCount
from pretalx.common.tables.filters import FilterChoice, MultiChoiceFilter


pytestmark = pytest.mark.unit


def _make_filter(with_counts, label, choices):
    return SimpleNamespace(
        with_counts=with_counts,
        label=label,
        choices=choices,
        _colors=lambda: None,
    )


def test_V2_260_BB_05():
    fake = _make_filter(with_counts=True, label="Tags", choices=[])
    widget = MultiChoiceFilter.get_widget(fake)
    assert isinstance(widget, SelectMultipleWithCount)
    assert widget.choices == []


def test_V2_260_BB_06():
    fake = _make_filter(
        with_counts=True,
        label="Tags",
        choices=[FilterChoice("a", "Alpha", count=0)],
    )
    widget = MultiChoiceFilter.get_widget(fake)
    assert len(widget.choices) == 1
    assert widget.choices[0][1].count == 0


def test_V2_260_BB_07():
    fake = _make_filter(
        with_counts=True,
        label="Tags",
        choices=[FilterChoice("a", "Alpha", count=1)],
    )
    widget = MultiChoiceFilter.get_widget(fake)
    assert len(widget.choices) == 1
    assert widget.choices[0][1].count == 1
