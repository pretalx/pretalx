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


def test_get_font_definitions_returns_empty_when_nothing_selected():
    assert fonts_module.get_font_definitions({"A": {}}, []) == ""


def test_get_font_css_returns_empty_when_no_fonts_configured(monkeypatch):
    event = SimpleNamespace(display_settings={})
    called = []
    monkeypatch.setattr(
        fonts_module, "get_fonts", lambda ev: called.append(ev) or {}
    )

    assert fonts_module.get_font_css(event) == ""
    assert called == []


def test_get_font_css_returns_empty_when_no_registered_or_matching_fonts(
    monkeypatch,
):
    event = SimpleNamespace(
        display_settings={"heading_font": "Missing", "text_font": "AlsoMissing"}
    )
    monkeypatch.setattr(fonts_module, "get_fonts", lambda ev: {})
    assert fonts_module.get_font_css(event) == ""

    monkeypatch.setattr(
        fonts_module, "get_fonts", lambda ev: {"OtherFont": {"regular": {}}}
    )
    assert fonts_module.get_font_css(event) == ""


def test_get_font_css_heading_only_without_font_face(monkeypatch):
    event = SimpleNamespace(display_settings={"heading_font": "HeadFont"})
    monkeypatch.setattr(
        fonts_module,
        "get_fonts",
        lambda ev: {"HeadFont": {"regular": {"svg": "no-supported-fmt.svg"}}},
    )

    css = fonts_module.get_font_css(event)

    assert "@font-face" not in css
    assert '--font-family-title: "HeadFont", var(--font-fallback);' in css
    assert "--font-family:" not in css


def test_get_font_css_text_and_both_fonts_with_font_face(monkeypatch):
    monkeypatch.setattr(fonts_module, "static", lambda path: f"/static/{path}")
    registered = {
        "HeadFont": {"regular": {"woff2": "head.woff2"}},
        "BodyFont": {"regular": {"woff2": "body.woff2"}},
    }
    monkeypatch.setattr(fonts_module, "get_fonts", lambda ev: registered)

    text_only_event = SimpleNamespace(display_settings={"text_font": "BodyFont"})
    text_only_css = fonts_module.get_font_css(text_only_event)
    assert "@font-face" in text_only_css
    assert '--font-family: "BodyFont", var(--font-fallback);' in text_only_css
    assert "--font-family-title:" not in text_only_css

    both_event = SimpleNamespace(
        display_settings={"heading_font": "HeadFont", "text_font": "BodyFont"}
    )
    both_css = fonts_module.get_font_css(both_event)
    assert '--font-family-title: "HeadFont", var(--font-fallback);' in both_css
    assert '--font-family: "BodyFont", var(--font-fallback);' in both_css
