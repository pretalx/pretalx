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


@pytest.mark.parametrize(
    "c, expected",
    [
        (0.02, 0.0015480), (0.5, 0.2140411), (0, 0.0), (0.03928, 0.0030402), (1, 1.0),
        (0.01, 0.000774), (0.03927, 0.0030395), (0.03929, 0.0030403), (0.99, 0.9774019),
    ],
    ids=[f"U342-BB-{i:02d}" for i in range(1, 10)],
)
def test_channel_luminance(c, expected):
    assert _channel_luminance(c) == pytest.approx(expected, abs=1e-6)


def test_U342_BB_10():
    assert _channel_luminance(-0.01) == pytest.approx(-0.000774, abs=1e-6)
    assert _channel_luminance(1.01) == pytest.approx(1.0229, abs=1e-4)
