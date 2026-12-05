# U237 (detect_markdown) — Bộ test Phân hoạch
import pytest
from pretalx.common.templatetags.rich_text import render_markdown
from pretalx.common.text.diff import detect_markdown, render_diff


@pytest.mark.parametrize('texts, expected', [(['a *b*', '[x](http://y)', 'snake_case'], True), (['a\nb', '- item', '1. item', '> q'], True), (['plain text'], False), (['#hashtag'], False), ([None, '', 5], False)], ids=['U237-BB-01', 'U237-BB-02', 'U237-BB-03', 'U237-BB-04', 'U237-BB-05'])
def test_detect_markdown(texts, expected):
    assert [detect_markdown(t) for t in texts] == [expected] * len(texts)
