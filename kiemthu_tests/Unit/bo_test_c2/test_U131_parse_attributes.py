# U131 (parse_attributes) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.template import TemplateSyntaxError
from pretalx.common.components import parse_attributes


pytestmark = pytest.mark.unit

def _token(contents):
    return SimpleNamespace(split_contents=lambda: contents.split())

def _parser():
    return SimpleNamespace(compile_filter=lambda value: f"FILTER({value})")


def test_parse_attributes_empty_and_valid_pairs():
    assert parse_attributes(_parser(), _token("card"), props={"title"}) == {}

    attrs = parse_attributes(
        _parser(),
        _token("card title='Hello' count=3"),
        props={"title", "count"},
    )
    assert attrs == {"title": "FILTER('Hello')", "count": "FILTER(3)"}


@pytest.mark.parametrize("raw_token", ("card title", "card title="))
def test_parse_attributes_rejects_malformed_pair(raw_token):
    with pytest.raises(TemplateSyntaxError, match="takes attribute=value pairs"):
        parse_attributes(_parser(), _token(raw_token), props={"title"})


def test_parse_attributes_rejects_unknown_attribute_with_and_without_slots():
    with pytest.raises(
        TemplateSyntaxError, match="Accepted attributes: none\\.$"
    ):
        parse_attributes(_parser(), _token("card foo=1"), props=())

    with pytest.raises(
        TemplateSyntaxError,
        match="Accepted attributes: title\\. Slots: footer, header\\.",
    ):
        parse_attributes(
            _parser(),
            _token("card foo=1"),
            props={"title"},
            slots={"header", "footer"},
        )


def test_parse_attributes_rejects_duplicate_attribute():
    with pytest.raises(TemplateSyntaxError, match="attribute 'title' twice"):
        parse_attributes(
            _parser(),
            _token("card title=1 title=2"),
            props={"title"},
        )
