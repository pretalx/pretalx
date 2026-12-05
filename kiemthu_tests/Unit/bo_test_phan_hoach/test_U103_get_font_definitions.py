# U103 (get_font_definitions) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from django.test import override_settings
from pretalx.common.fonts import get_font_css, get_font_definitions


@pytest.mark.parametrize('fonts, selected_fonts, expected_substrings, unexpected_substrings, exact', [({'Foo': {'italic': {'woff': 'fonts/foo-i.woff'}}}, ['Foo'], ['  font-style: italic;', '  font-weight: normal;', "format('woff')"], [], None), ({'Foo': {'bold': {'truetype': 'fonts/foo-b.ttf'}}}, ['Foo'], ['  font-style: normal;', '  font-weight: bold;', "format('truetype')"], [], None), ({'Foo': {'bolditalic': {'woff2': 'f.woff2'}}}, ['Foo'], ['  font-style: italic;', '  font-weight: bold;'], [], None), ({'Foo': {'regular': {'woff2': 'fonts/foo.woff2'}}}, ['Bar'], [], [], ''), ({'Foo': {'sample': 'Foo text', 'regular': {'woff2': 'fonts/foo.woff2'}}}, ['Foo'], ['@font-face {'], ['sample'], None)], ids=['U103-BB-01', 'U103-BB-02', 'U103-BB-03', 'U103-BB-04', 'U103-BB-05'])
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
