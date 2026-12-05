# U160 (Button.__init__) — Bộ test Phân hoạch
import pytest
from pretalx.common.text.phrases import phrases
from pretalx.common.ui import Button, _channel_luminance


class Sub(Button):
    icon = "plus"


def test_U160_BB_01():
    b = Button()
    assert (b.label, b.color, b.size, b.icon, b.type, b.id, b.name, b.value, b.extra_classes) == (
        phrases.base.save, "success", "", None, "submit", None, "", "", "",
    )
    assert b.template_context == ("label", "color", "size", "icon", "extra_classes", "name", "value", "type", "id")


def test_U160_BB_02():
    b = Button(label="Delete", color="danger", size="sm", _type="button", _id="del", name="action",
               value="delete", extra_classes="w-100", icon="trash")
    assert (b.label, b.color, b.size, b.type, b.id, b.name, b.value, b.extra_classes, b.icon) == (
        "Delete", "danger", "sm", "button", "del", "action", "delete", "w-100", "trash",
    )


def test_U160_BB_03():
    assert Sub(icon=None).icon is None


def test_U160_BB_04():
    assert Sub().icon == "plus"
