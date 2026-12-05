# U341 (render_markdown_plaintext) — Bộ test Hộp trắng (C2)
import pytest
from pretalx.common.templatetags.rich_text import render_markdown_plaintext


pytestmark = pytest.mark.unit


@pytest.mark.parametrize("text", ("", None))
def test_render_markdown_plaintext_empty_returns_empty_string(text):
    assert render_markdown_plaintext(text) == ""


def test_render_markdown_plaintext_strips_tags_and_whitespace():
    result = render_markdown_plaintext("  **Hello** [world](https://example.com)  ")

    assert result == "Hello world"
