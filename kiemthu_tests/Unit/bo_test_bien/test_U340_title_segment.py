# U340 (title_segment) — Bộ test Biên
import pytest
from pretalx.common.templatetags.page_title import title_segment


def test_U340_BB_06():
    assert [title_segment(v) for v in ("", "   ", "::")] == ["", "", ""]
