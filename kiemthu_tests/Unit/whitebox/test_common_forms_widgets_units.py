from types import SimpleNamespace

import pytest
from django.forms.models import ModelChoiceIteratorValue

from pretalx.common.forms import widgets as widgets_mod

pytestmark = pytest.mark.unit


def test_add_attribute_creates_dict_and_handles_missing_none_and_existing():
    assert widgets_mod.add_attribute(None, "class", "new-cls") == {"class": "new-cls"}
    assert widgets_mod.add_attribute({"class": None}, "class", "new-cls") == {
        "class": "new-cls"
    }
    assert widgets_mod.add_attribute({"class": "  base  "}, "class", "extra") == {
        "class": "base extra"
    }


@pytest.mark.parametrize(
    ("locales", "enabled_locales", "id_", "expected"),
    (
        ([], {"en"}, "id_title", ""),
        (["de", "fr"], {"en"}, "id_title", ""),
        (["de", "en"], {"en"}, "", ""),
        (["de", "en"], {"en"}, "id_title", "id_title_1"),
    ),
)
def test_i18n_label_mixin_id_for_label(locales, enabled_locales, id_, expected):
    mixin = widgets_mod.I18nLabelMixin()
    mixin.locales = locales
    mixin.enabled_locales = enabled_locales

    assert mixin.id_for_label(id_) == expected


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
