# U051 (get_font_css) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from django.test import override_settings
from pretalx.common.fonts import get_font_css, get_font_definitions


@pytest.mark.parametrize(
    "display_settings, fonts_return, expected_exact, expected_in, expected_not_in",
    [
        (
            {"heading_font": "Foo"},
            {"Foo": {"regular": {"woff2": "f.woff2"}}},
            None,
            ["@font-face {", ':root {\n  --font-family-title: "Foo", var(--font-fallback);\n}'],
            ["--font-family:"],
        ),
        (
            {"text_font": "Foo"},
            {"Foo": {"regular": {"woff2": "f.woff2"}}},
            None,
            ["@font-face {", ':root {\n  --font-family: "Foo", var(--font-fallback);\n}'],
            ["--font-family-title:"],
        ),
        (
            {"heading_font": "Foo", "text_font": "Foo"},
            {"Foo": {"regular": {"otf": "f.otf"}}},
            ':root {\n  --font-family-title: "Foo", var(--font-fallback);\n  --font-family: "Foo", var(--font-fallback);\n}',
            [],
            ["@font-face"],
        ),
        (
            {"heading_font": "Bar"},
            {"Foo": {"regular": {"woff2": "f.woff2"}}},
            "",
            [],
            [],
        ),
        (
            {"heading_font": "Foo", "text_font": "Bar"},
            {"Foo": {"regular": {"woff2": "f.woff2"}}},
            None,
            ["@font-face {", '--font-family-title: "Foo"'],
            ["--font-family:"],
        ),
        (
            {"heading_font": "Foo"},
            {},
            "",
            [],
            [],
        ),
    ],
    ids=[
        "U051-BB-01",
        "U051-BB-02",
        "U051-BB-03",
        "U051-BB-04",
        "U051-BB-05",
        "U051-BB-06",
    ],
)
def test_get_font_css(mocker, display_settings, fonts_return, expected_exact, expected_in, expected_not_in):
    mocker.patch("pretalx.common.fonts.get_fonts", return_value=fonts_return)
    event = SimpleNamespace(display_settings=display_settings)
    with override_settings(STATIC_URL="/static/"):
        result = get_font_css(event)
    if expected_exact is not None:
        assert result == expected_exact
    for sub in expected_in:
        assert sub in result
    for sub in expected_not_in:
        assert sub not in result
