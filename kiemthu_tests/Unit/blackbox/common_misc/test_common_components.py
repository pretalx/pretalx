from types import SimpleNamespace

import pytest
from django.template.base import TemplateSyntaxError

from pretalx.common.components import parse_attributes


@pytest.mark.parametrize(
    "bits, props, slots, expected_keys",
    [
        (["link", "href='a=b'"], {"href"}, ("body",), {"href": "'a=b'"}),
        (["button"], {"label", "color"}, (), {}),
        (["button", "label='Save'"], {"label", "color"}, (), {"label": "'Save'"}),
        (
            ["button", "label='Save'", "color='danger'"],
            {"label", "color"},
            (),
            {"label": "'Save'", "color": "'danger'"},
        ),
    ],
    ids=["U131-BB-01", "U131-BB-07", "U131-BB-08", "U131-BB-09"],
)
def test_parse_attributes_valid(mocker, bits, props, slots, expected_keys):
    parser = mocker.MagicMock()
    parser.compile_filter.side_effect = lambda v: f"compiled:{v}"
    token = SimpleNamespace(split_contents=lambda: bits)
    result = parse_attributes(parser, token, props, slots)
    assert result == {k: f"compiled:{v}" for k, v in expected_keys.items()}
    assert parser.compile_filter.call_count == len(expected_keys)


@pytest.mark.parametrize(
    "bits, props, slots, expected_msg",
    [
        (["button", "label"], {"label"}, (), "{% button %} takes attribute=value pairs, but got 'label'."),
        (["button", "label="], {"label"}, (), "{% button %} takes attribute=value pairs, but got 'label='."),
        (
            ["button", "size='sm'"],
            {"label", "color"},
            (),
            "{% button %} got an unknown attribute 'size'. Accepted attributes: color, label.",
        ),
        (
            ["card", "x='1'"],
            set(),
            ("footer", "body"),
            "{% card %} got an unknown attribute 'x'. Accepted attributes: none. Slots: body, footer.",
        ),
        (
            ["button", "label='a'", "label='b'"],
            {"label"},
            (),
            "{% button %} got the attribute 'label' twice.",
        ),
    ],
    ids=["U131-BB-02", "U131-BB-03", "U131-BB-04", "U131-BB-05", "U131-BB-06"],
)
def test_parse_attributes_errors(mocker, bits, props, slots, expected_msg):
    parser = mocker.MagicMock()
    token = SimpleNamespace(split_contents=lambda: bits)
    with pytest.raises(TemplateSyntaxError) as exc:
        parse_attributes(parser, token, props, slots)
    assert str(exc.value) == expected_msg
