# U044 (ProfilePictureWidget.get_context) — Bộ test Phân hoạch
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


def test_U044_BB_01():
    w = _make_pic_widget(is_required=False, stored_filename=None)
    ctx = w.get_context("pic", None, None)["widget"]
    assert ctx["widget_id"] == "pic"
    assert ctx["action"] == "keep"
    assert ctx["stored_filename"] is None
    assert ctx["can_remove"] is True


def test_U044_BB_02():
    w = _make_pic_widget(is_required=False, stored_filename="tmp.png")
    ctx = w.get_context("pic", {"action": "keep"}, {"id": "id_pic"})["widget"]
    assert ctx["widget_id"] == "id_pic"
    assert ctx["action"] == "upload"
    assert ctx["stored_filename"] == "tmp.png"
    assert ctx["can_remove"] is True


def test_U044_BB_03():
    w = _make_pic_widget(is_required=False, stored_filename=None)
    ctx = w.get_context("pic", {"action": "remove"}, {"class": "x"})["widget"]
    assert ctx["widget_id"] == "pic"
    assert ctx["action"] == "remove"
    assert ctx["current_picture"] is None
    assert ctx["can_remove"] is False


def test_U044_BB_04():
    w = _make_pic_widget()
    ctx = w.get_context("pic", {"action": "select_5"}, None)["widget"]
    assert ctx["current_picture"] == {"pk": 5, "url": "/m/5.png", "thumbnail_url": "/m/5t.png"}
    by_pk = {p["pk"]: p["is_current"] for p in ctx["other_pictures"]}
    assert by_pk == {5: True, 3: False}


def test_U044_BB_05():
    w = _make_pic_widget()
    ctx = w.get_context("pic", {"action": "select_99"}, None)["widget"]
    assert ctx["action"] == "select_99"
    assert ctx["current_picture"]["pk"] == 3


def test_U044_BB_06():
    w = _make_pic_widget()
    ctx = w.get_context("pic", {"action": "foo"}, None)["widget"]
    assert ctx["action"] == "foo"
    assert ctx["current_picture"]["pk"] == 3


def test_U044_BB_07():
    w = _make_pic_widget(is_required=True)
    ctx = w.get_context("pic", None, None)["widget"]
    assert ctx["can_remove"] is False
