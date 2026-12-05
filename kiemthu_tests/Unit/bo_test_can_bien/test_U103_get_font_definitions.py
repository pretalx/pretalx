# U103 (get_font_definitions) — Bộ test Cận biên
from types import SimpleNamespace
import pytest
from django.test import override_settings
from pretalx.common.fonts import get_font_css, get_font_definitions


@pytest.mark.parametrize('fonts, selected_fonts, expected_substrings, unexpected_substrings, exact', [({'Foo': {'regular': {'woff2': 'fonts/foo.woff2'}}}, ['Foo'], [], [], '@font-face {\n  font-family: "Foo";\n  font-style: normal;\n  font-weight: normal;\n  src: url(\'/static/fonts/foo.woff2\') format(\'woff2\');\n  font-display: swap;\n}'), ({'Foo': {'regular': {'woff2': 'foo.woff2'}}, 'Bar': {'regular': {'woff2': 'bar.woff2'}}}, ['Foo', 'Bar'], [], [], None)], ids=['U103-BB-09', 'U103-BB-10'])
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
