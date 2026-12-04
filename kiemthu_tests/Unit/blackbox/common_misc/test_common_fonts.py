from types import SimpleNamespace

import pytest
from django.test import override_settings

from pretalx.common.fonts import get_font_css, get_font_definitions


@pytest.mark.parametrize(
    "fonts, selected_fonts, expected_substrings, unexpected_substrings, exact",
    [
        (
            {"Foo": {"italic": {"woff": "fonts/foo-i.woff"}}},
            ["Foo"],
            ["  font-style: italic;", "  font-weight: normal;", "format('woff')"],
            [],
            None,
        ),
        (
            {"Foo": {"bold": {"truetype": "fonts/foo-b.ttf"}}},
            ["Foo"],
            ["  font-style: normal;", "  font-weight: bold;", "format('truetype')"],
            [],
            None,
        ),
        (
            {"Foo": {"bolditalic": {"woff2": "f.woff2"}}},
            ["Foo"],
            ["  font-style: italic;", "  font-weight: bold;"],
            [],
            None,
        ),
        (
            {"Foo": {"regular": {"woff2": "fonts/foo.woff2"}}},
            ["Bar"],
            [],
            [],
            "",
        ),
        (
            {"Foo": {"sample": "Foo text", "regular": {"woff2": "fonts/foo.woff2"}}},
            ["Foo"],
            ["@font-face {"],
            ["sample"],
            None,
        ),
        (
            {"Foo": {"regular": {"woff2": "fonts/foo.woff2"}}},
            [],
            [],
            [],
            "",
        ),
        (
            {"Foo": {"regular": {"truetype": "a.ttf", "woff": "a.woff", "woff2": "a.woff2"}}},
            ["Foo"],
            [
                "src: url('/static/a.woff2') format('woff2'), url('/static/a.woff') format('woff'), url('/static/a.ttf') format('truetype');"
            ],
            [],
            None,
        ),
        (
            {"Foo": {"regular": {"otf": "a.otf"}}},
            ["Foo"],
            [],
            [],
            "",
        ),
        (
            {"Foo": {"regular": {"woff2": "fonts/foo.woff2"}}},
            ["Foo"],
            [],
            [],
            (
                '@font-face {\n  font-family: "Foo";\n  font-style: normal;\n  font-weight: normal;\n'
                "  src: url('/static/fonts/foo.woff2') format('woff2');\n  font-display: swap;\n}"
            ),
        ),
        (
            {
                "Foo": {"regular": {"woff2": "foo.woff2"}},
                "Bar": {"regular": {"woff2": "bar.woff2"}},
            },
            ["Foo", "Bar"],
            [],
            [],
            None,
        ),
    ],
    ids=[
        "U103-BB-01",
        "U103-BB-02",
        "U103-BB-03",
        "U103-BB-04",
        "U103-BB-05",
        "U103-BB-06",
        "U103-BB-07",
        "U103-BB-08",
        "U103-BB-09",
        "U103-BB-10",
    ],
)
def test_get_font_definitions(fonts, selected_fonts, expected_substrings, unexpected_substrings, exact):
    with override_settings(STATIC_URL="/static/"):
        result = get_font_definitions(fonts, selected_fonts)
    if exact is not None:
        assert result == exact
    for sub in expected_substrings:
        assert sub in result
    for sub in unexpected_substrings:
        assert sub not in result
    if selected_fonts == ["Foo", "Bar"]:
        assert result.count("@font-face {") == 2
        assert result.index('"Foo"') < result.index('"Bar"')
    if selected_fonts == ["Foo"] and "sample" in fonts.get("Foo", {}):
        assert result.count("@font-face {") == 1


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
