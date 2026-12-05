# U340 (title_segment) — Bộ test Biên & Cận biên


import pytest


from pretalx.common.templatetags.page_title import title_segment


def test_U340_BB_06():
    assert [title_segment(v) for v in ("", "   ", "::")] == ["", "", ""]


@pytest.mark.parametrize('value, expected', [('a', 'a :: ')], ids=['U340-BB-07'])
def test_title_segment(value, expected):
    assert title_segment(value) == expected
