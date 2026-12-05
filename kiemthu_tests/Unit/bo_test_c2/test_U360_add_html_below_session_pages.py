# U360 (add_html_below_session_pages) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.templatetags import rich_text as rich_text_module
from pretalx.orga import receivers as orga_receivers


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("display_settings", "expected"),
    (
        ({}, ""),
        ({"texts": {"agenda_session_below": ""}}, ""),
        ({"texts": {"agenda_session_below": "**Note**"}}, "rendered:**Note**"),
    ),
)
def test_add_html_below_session_pages(monkeypatch, display_settings, expected):
    request = SimpleNamespace(event=SimpleNamespace(display_settings=display_settings))
    monkeypatch.setattr(rich_text_module, "rich_text", lambda text: f"rendered:{text}")

    result = orga_receivers.add_html_below_session_pages(
        sender=None, request=request, submission=None
    )

    assert result == expected
