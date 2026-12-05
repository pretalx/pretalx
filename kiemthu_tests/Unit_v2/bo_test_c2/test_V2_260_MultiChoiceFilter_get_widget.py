# V2-260 (MultiChoiceFilter.get_widget) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.tables import filters as filters_module
from pretalx.common.tables.filters import MultiChoiceFilter


pytestmark = pytest.mark.unit


class _StubWidget:
    def __init__(self, attrs=None, color_field=None):
        self.attrs = attrs
        self.color_field = color_field
        self.choices = []


def test_V2_260_c2_with_counts_true(monkeypatch):
    monkeypatch.setattr(filters_module, "SelectMultipleWithCount", _StubWidget)
    monkeypatch.setattr(
        filters_module, "CountableOption", lambda label, count: (label, count)
    )
    fake = SimpleNamespace(
        with_counts=True,
        label="Tracks",
        choices=[
            SimpleNamespace(value="1", label="A", count=2),
            SimpleNamespace(value="2", label="B", count=None),
        ],
        _colors=lambda: "color_map",
    )
    widget = MultiChoiceFilter.get_widget(fake)
    assert isinstance(widget, _StubWidget)
    assert widget.attrs == {"title": "Tracks", "data-deferred": "true"}
    assert widget.color_field == "color_map"
    assert widget.choices == [("1", ("A", 2)), ("2", ("B", 0))]


def test_V2_260_c2_with_counts_false(monkeypatch):
    monkeypatch.setattr(filters_module, "EnhancedSelectMultiple", _StubWidget)
    fake = SimpleNamespace(
        with_counts=False,
        label=None,
        choices=[SimpleNamespace(value="1", label="A", count=2)],
        _colors=lambda: None,
    )
    widget = MultiChoiceFilter.get_widget(fake)
    assert isinstance(widget, _StubWidget)
    assert widget.attrs == {"title": "", "data-deferred": "true"}
    assert widget.color_field is None
    assert widget.choices == [("1", "A")]
