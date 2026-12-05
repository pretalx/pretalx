# U017 (render_diff) — Bộ test Biên & Cận biên


import pytest


from pretalx.common.templatetags.rich_text import render_markdown


from pretalx.common.text.diff import detect_markdown, render_diff


@pytest.mark.parametrize('old, new, kwargs, is_diff', [('a' * 10, 'b' * 9, {'threshold': 10}, True), ('a' * 9, 'b' * 9, {'threshold': 10}, False), ('a' * 11, 'b' * 11, {'threshold': 10}, True)], ids=['U017-BB-08', 'U017-BB-09', 'U017-BB-10'])
def test_render_diff_simple(old, new, kwargs, is_diff):
    res = render_diff(old, new, **kwargs)
    if is_diff:
        assert res["is_diff"] is True
    else:
        assert res == {"is_diff": False}
