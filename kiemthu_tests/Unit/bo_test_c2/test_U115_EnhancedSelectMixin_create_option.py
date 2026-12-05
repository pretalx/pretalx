# U115 (EnhancedSelectMixin.create_option) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.forms.models import ModelChoiceIteratorValue
from pretalx.common.forms import widgets as widgets_mod


pytestmark = pytest.mark.unit

class _DummyQuerySet:
    def __init__(self, items):
        self._items = items

    def filter(self, *args, **kwargs):
        return self

    def annotate(self, *args, **kwargs):
        return self

    def select_related(self, *args, **kwargs):
        return self

    def prefetch_related(self, *args, **kwargs):
        return self

    def order_by(self, *args, **kwargs):
        return self._items

def _make_picture(pk, url, thumb_url=None, has_avatar=True, event_count=0, speakers=()):
    return SimpleNamespace(
        pk=pk,
        has_avatar=has_avatar,
        avatar=SimpleNamespace(url=url),
        get_avatar_url=lambda thumbnail="default": thumb_url,
        event_count=event_count,
        speakers=SimpleNamespace(all=lambda: list(speakers)),
    )


def test_enhanced_select_mixin_create_option_with_instance_fields():
    widget = widgets_mod.EnhancedSelectMixin(
        description_field="description", color_field="color"
    )
    val_with_both = ModelChoiceIteratorValue(
        1, SimpleNamespace(description="Desc", color="#fff")
    )
    opt_both = widget.create_option("field", val_with_both, "Label", False, 0)
    assert opt_both["attrs"]["data-description"] == "Desc"
    assert opt_both["attrs"]["data-color"] == "#fff"

    val_with_empty = ModelChoiceIteratorValue(
        2, SimpleNamespace(description="", color=None)
    )
    opt_empty = widget.create_option("field", val_with_empty, "Label", False, 1)
    assert "data-description" not in opt_empty["attrs"]
    assert "data-color" not in opt_empty["attrs"]

    widget_no_fields = widgets_mod.EnhancedSelectMixin()
    opt_no_fields = widget_no_fields.create_option(
        "field", val_with_both, "Label", False, 2
    )
    assert "data-description" not in opt_no_fields["attrs"]
    assert "data-color" not in opt_no_fields["attrs"]


@pytest.mark.parametrize(
    ("value", "color_field", "expected_color"),
    (
        ("", lambda v: f"c-{v}", "c-"),
        ("plain", "color_attr", None),
        ("plain", lambda v: f"c-{v}", "c-plain"),
    ),
)
def test_enhanced_select_mixin_create_option_without_instance(
    value, color_field, expected_color
):
    widget = widgets_mod.EnhancedSelectMixin(color_field=color_field)
    option = widget.create_option("field", value, "Label", False, 0)

    if expected_color is None:
        assert "data-color" not in option["attrs"]
    else:
        assert option["attrs"]["data-color"] == expected_color
