# U271 (add_attribute) — Bộ test Phân hoạch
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


@pytest.mark.parametrize(
    "attrs, attr, css_class, expected",
    [
        (None, "class", "b", {"class": "b"}),
        ({}, "class", "b", {"class": "b"}),
        ({"class": None}, "class", "b", {"class": "b"}),
        ({"class": "  a  "}, "class", "", {"class": "a"}),
    ],
    ids=["U271-BB-01", "U271-BB-02", "U271-BB-04", "U271-BB-05"],
)
def test_add_attribute_pure(attrs, attr, css_class, expected):
    original = dict(attrs) if isinstance(attrs, dict) else None
    result = add_attribute(attrs, attr, css_class)
    assert result == expected
    if attrs is not None and not attrs:
        assert attrs == original


def test_U271_BB_03():
    attrs = {"class": "a"}
    result = add_attribute(attrs, "class", "b")
    assert result == {"class": "a b"}
    assert result is attrs
