# U341 (render_markdown_plaintext) — Bộ test Phân hoạch
import re
from pretalx.common.templatetags.rich_text import render_markdown_plaintext


def test_U341_BB_01():
    assert render_markdown_plaintext("**bold** text") == "bold text"


def test_U341_BB_02():
    result = render_markdown_plaintext("<script>alert(1)</script>hi")
    assert not re.search(r"<[^>]+>", result)
    assert "hi" in result


def test_U341_BB_03():
    result = render_markdown_plaintext("  # Title\n\npara  ")
    # SAI_BANG: "  # Title" (thụt 2 space) không phải heading với Python-Markdown -> giữ "#"
    assert result == "# Title\n\npara"
    assert result == result.strip()
    assert "Title" in result and "para" in result


def test_U341_BB_04():
    assert render_markdown_plaintext(42) == "42"


def test_U341_BB_05():
    assert [render_markdown_plaintext(None), render_markdown_plaintext("")] == ["", ""]
