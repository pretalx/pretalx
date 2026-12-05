# U071 (ProfilePictureWidget.picture_options) — Bộ test Hộp trắng (C2)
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


def test_profile_picture_widget_picture_options_without_user_or_upload_only():
    no_avatar = _make_picture(1, "/a.webp", has_avatar=False)
    widget = widgets_mod.ProfilePictureWidget(
        user=None, current_picture=no_avatar, upload_only=False
    )
    assert widget.picture_options == {"current_picture": None, "other_pictures": []}

    current = _make_picture(2, "/b.webp", thumb_url=None, has_avatar=True)
    widget_upload_only = widgets_mod.ProfilePictureWidget(
        user=SimpleNamespace(pk=1), current_picture=current, upload_only=True
    )
    assert widget_upload_only.picture_options == {
        "current_picture": {"pk": 2, "url": "/b.webp", "thumbnail_url": "/b.webp"},
        "other_pictures": [],
    }


def test_profile_picture_widget_picture_options_lists_other_pictures(monkeypatch):
    pic_current = _make_picture(
        1,
        "/1.webp",
        thumb_url="/1-thumb.webp",
        event_count=1,
        speakers=[SimpleNamespace(event=SimpleNamespace(name="Conf A"))],
    )
    pic_one_no_speaker = _make_picture(
        2, "/2.webp", thumb_url=None, event_count=1, speakers=[]
    )
    pic_multi = _make_picture(3, "/3.webp", thumb_url="/3-thumb.webp", event_count=3)
    pic_zero = _make_picture(4, "/4.webp", thumb_url="/4-thumb.webp", event_count=0)

    monkeypatch.setattr(
        widgets_mod.ProfilePicture,
        "objects",
        _DummyQuerySet([pic_current, pic_one_no_speaker, pic_multi, pic_zero]),
    )

    widget = widgets_mod.ProfilePictureWidget(
        user=SimpleNamespace(pk=10), current_picture=pic_current, upload_only=False
    )
    options = widget.picture_options

    assert options["current_picture"] == {
        "pk": 1,
        "url": "/1.webp",
        "thumbnail_url": "/1-thumb.webp",
    }
    assert options["other_pictures"] == [
        {
            "pk": 1,
            "url": "/1.webp",
            "thumbnail_url": "/1-thumb.webp",
            "label": "Conf A",
            "is_current": True,
        },
        {
            "pk": 2,
            "url": "/2.webp",
            "thumbnail_url": "/2.webp",
            "label": "",
            "is_current": False,
        },
        {
            "pk": 3,
            "url": "/3.webp",
            "thumbnail_url": "/3-thumb.webp",
            "label": "3 events",
            "is_current": False,
        },
        {
            "pk": 4,
            "url": "/4.webp",
            "thumbnail_url": "/4-thumb.webp",
            "label": "",
            "is_current": False,
        },
    ]
