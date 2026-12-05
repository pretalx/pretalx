# U044 (ProfilePictureWidget.get_context) — Bộ test Hộp trắng (C2)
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


def test_profile_picture_widget_get_context_branches():
    base_options = {
        "current_picture": {"pk": 1, "url": "/1.webp", "thumbnail_url": "/1t.webp"},
        "other_pictures": [
            {
                "pk": 1,
                "url": "/1.webp",
                "thumbnail_url": "/1t.webp",
                "label": "A",
                "is_current": True,
            },
            {
                "pk": 2,
                "url": "/2.webp",
                "thumbnail_url": "/2t.webp",
                "label": "B",
                "is_current": False,
            },
        ],
    }

    widget = widgets_mod.ProfilePictureWidget()
    widget.picture_options = base_options
    ctx_default = widget.get_context("avatar", None, None)["widget"]
    assert ctx_default["widget_id"] == "avatar"
    assert ctx_default["action"] == "keep"
    assert ctx_default["stored_filename"] is None
    assert ctx_default["can_remove"] is True

    widget_upload = widgets_mod.ProfilePictureWidget()
    widget_upload.picture_options = base_options
    widget_upload.stored_filename = "tmp.webp"
    ctx_upload = widget_upload.get_context(
        "avatar", {"action": ""}, {"id": "custom_id"}
    )["widget"]
    assert ctx_upload["widget_id"] == "custom_id"
    assert ctx_upload["action"] == "upload"
    assert ctx_upload["stored_filename"] == "tmp.webp"
    assert ctx_upload["can_remove"] is True

    widget_remove = widgets_mod.ProfilePictureWidget()
    widget_remove.picture_options = base_options
    widget_remove.is_required = True
    ctx_remove = widget_remove.get_context("avatar", {"action": "remove"}, {})["widget"]
    assert ctx_remove["current_picture"] is None
    assert ctx_remove["can_remove"] is False

    widget_select = widgets_mod.ProfilePictureWidget()
    widget_select.picture_options = base_options
    ctx_select = widget_select.get_context("avatar", {"action": "select_2"}, {})[
        "widget"
    ]
    assert ctx_select["current_picture"] == {
        "pk": 2,
        "url": "/2.webp",
        "thumbnail_url": "/2t.webp",
    }
    assert [p["is_current"] for p in ctx_select["other_pictures"]] == [False, True]

    widget_missing = widgets_mod.ProfilePictureWidget()
    widget_missing.picture_options = base_options
    ctx_missing = widget_missing.get_context("avatar", {"action": "select_999"}, {})[
        "widget"
    ]
    assert ctx_missing["current_picture"]["pk"] == 1
