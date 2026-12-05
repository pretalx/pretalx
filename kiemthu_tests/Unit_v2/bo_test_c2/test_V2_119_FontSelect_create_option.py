# V2-119 (FontSelect.create_option) — Bộ test Hộp trắng (C2)
import pytest

from pretalx.common.forms.widgets import EnhancedSelect
from pretalx.orga.forms.widgets import FontSelect

pytestmark = pytest.mark.unit


@pytest.fixture
def stub_super(monkeypatch):
    monkeypatch.setattr(
        EnhancedSelect,
        "create_option",
        lambda self, name, value, label, selected, index, subindex=None, attrs=None: {
            "name": name,
            "value": value,
            "label": label,
            "selected": selected,
            "index": index,
            "attrs": dict(attrs or {}),
        },
    )


def test_c2_value_in_fonts_with_sample(stub_super):
    """Phủ nhánh L136→L137 (Đúng) và L139→L140 (Đúng)."""
    widget = FontSelect(fonts={"Inter": {"sample": "Sample text"}})
    option = widget.create_option("font", "Inter", "Inter", False, 0)
    assert option["attrs"]["data-font-family"] == "Inter"
    assert option["attrs"]["data-font-sample"] == "Sample text"


def test_c2_value_in_fonts_without_sample(stub_super):
    """Phủ nhánh L136→L137 (Đúng) và L139→L143 (Sai)."""
    widget = FontSelect(fonts={"Inter": {}})
    option = widget.create_option("font", "Inter", "Inter", False, 0)
    assert option["attrs"]["data-font-family"] == "Inter"
    assert "data-font-sample" not in option["attrs"]


def test_c2_empty_value_with_default_font(stub_super):
    """Phủ nhánh L136→L141 (Sai) và L141→L142 (Đúng)."""
    widget = FontSelect(fonts={"Inter": {}}, default_font="Lato")
    option = widget.create_option("font", "", "Default", False, 0)
    assert option["attrs"]["data-font-family"] == "Lato"


def test_c2_else_no_default_or_unknown_value(stub_super):
    """Phủ nhánh L136→L141 (Sai) và L141→L143 (Sai)."""
    widget_no_default = FontSelect(fonts={}, default_font=None)
    assert "data-font-family" not in widget_no_default.create_option(
        "font", "", "Default", False, 0
    )["attrs"]

    widget_unknown = FontSelect(fonts={"Inter": {}}, default_font="Lato")
    assert "data-font-family" not in widget_unknown.create_option(
        "font", "Other", "Other", False, 1
    )["attrs"]
