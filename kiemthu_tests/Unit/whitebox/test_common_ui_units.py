import pytest

from pretalx.common.ui import Button, _channel_luminance

pytestmark = pytest.mark.unit


def test_button_init_uses_defaults():
    button = Button()

    assert button.label == Button.label
    assert button.color == "success"
    assert button.size == ""
    assert button.icon is None
    assert button.extra_classes == ""
    assert button.name == ""
    assert button.value == ""
    assert button.type == "submit"
    assert button.id is None
    assert button.template_context == (
        "label",
        "color",
        "size",
        "icon",
        "extra_classes",
        "name",
        "value",
        "type",
        "id",
    )


def test_button_init_with_custom_arguments_and_none_icon():
    custom = Button(
        label="Publish",
        color="primary",
        size="lg",
        icon="check",
        extra_classes="mt-2",
        name="action",
        value="publish",
        _type="button",
        _id="publish-btn",
    )
    without_icon = Button(icon=None)

    assert custom.label == "Publish"
    assert custom.color == "primary"
    assert custom.size == "lg"
    assert custom.icon == "check"
    assert custom.extra_classes == "mt-2"
    assert custom.name == "action"
    assert custom.value == "publish"
    assert custom.type == "button"
    assert custom.id == "publish-btn"
    assert without_icon.icon is None


@pytest.mark.parametrize(
    ("channel", "expected"),
    (
        (0.0, 0.0),
        (0.03928, 0.03928 / 12.92),
        (0.5, ((0.5 + 0.055) / 1.055) ** 2.4),
        (1.0, 1.0),
    ),
)
def test_channel_luminance(channel, expected):
    assert _channel_luminance(channel) == pytest.approx(expected)
