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


class _DummyI18nWidget(I18nLabelMixin):
    def __init__(self, locales, enabled_locales):
        self.locales = locales
        self.enabled_locales = enabled_locales


@pytest.mark.parametrize(
    "locales, enabled, id_, expected",
    [
        (["en", "de"], ["de"], "id_title", "id_title_1"),
        (["en", "de"], ["en"], "", ""),
        (["en"], ["de"], "id_name", ""),
        (["en", "de"], ["en", "de"], "id_name", "id_name_0"),
        (["en", "de", "fr"], ["fr"], "id_name", "id_name_2"),
        (["en", "de", "fr"], ["de"], "id_name", "id_name_1"),
    ],
    ids=[
        "U204-BB-01",
        "U204-BB-02",
        "U204-BB-03",
        "U204-BB-04",
        "U204-BB-05",
        "U204-BB-06",
    ],
)
def test_i18n_label_id_for_label(locales, enabled, id_, expected):
    widget = _DummyI18nWidget(locales, enabled)
    assert widget.id_for_label(id_) == expected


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


def test_U071_BB_01():
    widget = ProfilePictureWidget(user=None, current_picture=None)
    assert widget.picture_options == {"current_picture": None, "other_pictures": []}


@pytest.mark.django_db
def test_U071_BB_02():
    user = UserFactory()
    current = ProfilePictureFactory(user=user, avatar="")
    pic = ProfilePictureFactory(user=user, avatar=SimpleUploadedFile("b.png", b"img"))
    widget = ProfilePictureWidget(user=user, current_picture=current, upload_only=False)
    opts = widget.picture_options
    assert opts["current_picture"] is None
    assert len(opts["other_pictures"]) == 1
    assert opts["other_pictures"][0]["pk"] == pic.pk
    assert opts["other_pictures"][0]["label"] == ""
    assert opts["other_pictures"][0]["is_current"] is False


@pytest.mark.django_db
def test_U071_BB_03(mocker):
    user = UserFactory()
    event = EventFactory(name="PyCon")
    pic = ProfilePictureFactory(user=user, avatar=SimpleUploadedFile("a.png", b"img"))
    SpeakerFactory(user=user, event=event, profile_picture=pic)
    mocker.patch.object(type(pic), "get_avatar_url", return_value="/m/a_t.png")
    widget = ProfilePictureWidget(user=user, current_picture=pic)
    opts = widget.picture_options
    assert opts["current_picture"]["pk"] == pic.pk
    assert opts["current_picture"]["thumbnail_url"] == "/m/a_t.png"
    assert opts["other_pictures"][0]["label"] == "PyCon"
    assert opts["other_pictures"][0]["is_current"] is True


@pytest.mark.django_db
def test_U071_BB_04(mocker):
    user = UserFactory()
    pic1 = ProfilePictureFactory(user=user, avatar=SimpleUploadedFile("a.png", b"img"))
    ProfilePictureFactory(user=user, avatar=SimpleUploadedFile("b.png", b"img"))
    mocker.patch.object(type(pic1), "get_avatar_url", return_value=None)
    widget = ProfilePictureWidget(user=user, current_picture=pic1, upload_only=True)
    opts = widget.picture_options
    assert opts["current_picture"]["thumbnail_url"] == pic1.avatar.url
    assert opts["other_pictures"] == []


@pytest.mark.django_db
@pytest.mark.xfail(
    reason="NGHI LỖI: is_current trả None thay vì False khi current_picture=None",
    strict=True,
)
def test_U071_BB_05():
    user = UserFactory()
    e1, e2 = EventFactory(), EventFactory()
    pic = ProfilePictureFactory(user=user, avatar=SimpleUploadedFile("a.png", b"img"))
    SpeakerFactory(user=user, event=e1, profile_picture=pic)
    SpeakerFactory(user=user, event=e2, profile_picture=pic)
    widget = ProfilePictureWidget(user=user, current_picture=None)
    opts = widget.picture_options
    assert opts["other_pictures"][0]["label"] == "2 events"
    assert opts["other_pictures"][0]["is_current"] is False


@pytest.mark.django_db
def test_U071_BB_06():
    user = UserFactory()
    ProfilePictureFactory(user=user, avatar="")
    pic_b = ProfilePictureFactory(user=user, avatar=SimpleUploadedFile("b.png", b"img"))
    widget = ProfilePictureWidget(user=user, current_picture=None)
    opts = widget.picture_options
    assert [p["pk"] for p in opts["other_pictures"]] == [pic_b.pk]


@pytest.mark.django_db
def test_U071_BB_07():
    user = UserFactory()
    ProfilePictureFactory(user=user, avatar=SimpleUploadedFile("b.png", b"img"))
    widget = ProfilePictureWidget(user=user, current_picture=None)
    assert widget.picture_options["other_pictures"][0]["label"] == ""


@pytest.mark.django_db
def test_U071_BB_08():
    user = UserFactory()
    event = EventFactory(name="PyCon")
    pic = ProfilePictureFactory(user=user, avatar=SimpleUploadedFile("a.png", b"img"))
    SpeakerFactory(user=user, event=event, profile_picture=pic)
    widget = ProfilePictureWidget(user=user, current_picture=None)
    assert widget.picture_options["other_pictures"][0]["label"] == "PyCon"


@pytest.mark.django_db
def test_U071_BB_09():
    user = UserFactory()
    e1, e2 = EventFactory(), EventFactory()
    pic = ProfilePictureFactory(user=user, avatar=SimpleUploadedFile("a.png", b"img"))
    SpeakerFactory(user=user, event=e1, profile_picture=pic)
    SpeakerFactory(user=user, event=e2, profile_picture=pic)
    widget = ProfilePictureWidget(user=user, current_picture=None)
    assert widget.picture_options["other_pictures"][0]["label"] == "2 events"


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
