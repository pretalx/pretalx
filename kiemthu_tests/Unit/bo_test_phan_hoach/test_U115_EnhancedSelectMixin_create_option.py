# U115 (EnhancedSelectMixin.create_option) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from django.forms.models import ModelChoiceIteratorValue
from pretalx.common.forms.widgets import (
    EnhancedSelectMixin,
    I18nLabelMixin,
    ProfilePictureWidget,
    add_attribute,
)
from tests.factories import (
    EventFactory,
    ProfilePictureFactory,
    SpeakerFactory,
    UserFactory,
)


class _DummyI18nWidget(I18nLabelMixin):
    def __init__(self, locales, enabled_locales):
        self.locales = locales
        self.enabled_locales = enabled_locales

def _make_pic_widget(is_required=False, stored_filename=None):
    widget = ProfilePictureWidget()
    widget.is_required = is_required
    widget.stored_filename = stored_filename
    widget.__dict__["picture_options"] = {
        "current_picture": {"pk": 3, "url": "/m/3.png", "thumbnail_url": "/m/3t.png"},
        "other_pictures": [
            {"pk": 3, "url": "/m/3.png", "thumbnail_url": "/m/3t.png", "label": "E1", "is_current": True},
            {"pk": 5, "url": "/m/5.png", "thumbnail_url": "/m/5t.png", "label": "E2", "is_current": False},
        ],
    }
    return widget


def test_U115_BB_01():
    widget = EnhancedSelectMixin(description_field="description", color_field="color")
    inst = SimpleNamespace(description="Mô tả", color="#ff0000")
    opt = widget.create_option("f", ModelChoiceIteratorValue(1, inst), "L", False, 0)
    assert opt["attrs"]["data-description"] == "Mô tả"
    assert opt["attrs"]["data-color"] == "#ff0000"


def test_U115_BB_02():
    widget = EnhancedSelectMixin(description_field="description", color_field=None)
    inst = SimpleNamespace(description="")
    opt = widget.create_option("f", ModelChoiceIteratorValue(1, inst), "L", False, 0)
    assert "data-description" not in opt["attrs"]
    assert "data-color" not in opt["attrs"]


@pytest.mark.parametrize(
    "color_fn, value, expected_color",
    [
        (lambda v: "red" if v == "a" else None, "a", "red"),
        (lambda v: "x", "", "x"),
    ],
    ids=["U115-BB-03", "U115-BB-04"],
)
def test_enhanced_select_callable_color(color_fn, value, expected_color):
    widget = EnhancedSelectMixin(description_field=None, color_field=color_fn)
    opt = widget.create_option("f", value, "L", False, 0)
    assert opt["attrs"]["data-color"] == expected_color


@pytest.mark.xfail(
    reason="NGHI LỖI: color_field là callable gây TypeError khi value có instance",
    strict=True,
)
def test_U115_BB_05():
    widget = EnhancedSelectMixin(color_field=lambda v: "blue")
    inst = SimpleNamespace()
    opt = widget.create_option("f", ModelChoiceIteratorValue(1, inst), "L", False, 0)
    assert opt["attrs"]["data-color"] == "blue"
