# U103 (get_font_definitions) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common import fonts as fonts_module


pytestmark = pytest.mark.unit


def test_get_font_definitions_handles_variants_formats_and_skips(monkeypatch):
    monkeypatch.setattr(fonts_module, "static", lambda path: f"/static/{path}")
    fonts = {
        "CustomSans": {
            "meta": "not-a-dict",
            "empty": {"svg": "fonts/custom.svg"},
            "regular": {"woff2": "fonts/reg.woff2", "woff": "fonts/reg.woff"},
            "italic": {"truetype": "fonts/it.ttf"},
            "bold": {"woff2": "fonts/bold.woff2"},
            "bolditalic": {"woff": "fonts/bi.woff"},
        }
    }

    css = fonts_module.get_font_definitions(fonts, ["MissingFont", "CustomSans"])

    assert 'font-family: "CustomSans";' in css
    assert "url('/static/fonts/reg.woff2') format('woff2')" in css
    assert "url('/static/fonts/reg.woff') format('woff')" in css
    assert "font-style: normal;\n  font-weight: normal;" in css
    assert "font-style: italic;\n  font-weight: normal;" in css
    assert "font-style: normal;\n  font-weight: bold;" in css
    assert "font-style: italic;\n  font-weight: bold;" in css
    assert "fonts/custom.svg" not in css
