# U237 (detect_markdown) — Bộ test Biên & Cận biên


import pytest


from pretalx.common.templatetags.rich_text import render_markdown


from pretalx.common.text.diff import detect_markdown, render_diff


@pytest.mark.parametrize('texts, expected', [(['###### H'], True), (['####### H'], False)], ids=['U237-BB-06', 'U237-BB-07'])
def test_detect_markdown(texts, expected):
    assert [detect_markdown(t) for t in texts] == [expected] * len(texts)
