import pytest

from pretalx.common.templatetags.rich_text import render_markdown
from pretalx.common.text.diff import detect_markdown, render_diff


@pytest.mark.parametrize(
    "texts, expected",
    [
        (["a *b*", "[x](http://y)", "snake_case"], True),
        (["a\nb", "- item", "1. item", "> q"], True),
        (["plain text"], False),
        (["#hashtag"], False),
        ([None, "", 5], False),
        (["###### H"], True),
        (["####### H"], False),
    ],
    ids=[f"U237-BB-0{i}" for i in range(1, 8)],
)
def test_detect_markdown(texts, expected):
    assert [detect_markdown(t) for t in texts] == [expected] * len(texts)


def test_U017_BB_01():
    res = render_diff("hello world", "hello there")
    assert res["is_diff"] is True
    assert "hello " in res["old_html"] and "<del>world</del>" in res["old_html"]
    assert "<ins>there</ins>" in res["new_html"]


def test_U017_BB_02():
    res = render_diff("line1\nold *x*", "line1\nnew *x*", threshold=5)
    assert res["is_diff"] is True
    assert "<p>" in res["old_html"] and "<em>" in res["old_html"]
    assert "<del>old</del>" in res["old_html"]
    assert "<ins>new</ins>" in res["new_html"]


def test_U017_BB_03():
    res = render_diff("a <b>", "a <c>", markdown=False)
    assert res["is_diff"] is True
    assert "&lt;b&gt;" in res["old_html"] and "&lt;c&gt;" in res["new_html"]
    assert "<b>" not in res["old_html"]


def test_U017_BB_05():
    res = render_diff(None, "**x**")
    assert res == {"is_diff": False, "new_html": render_markdown("**x**")}
    assert "<strong>x</strong>" in res["new_html"]


@pytest.mark.parametrize(
    "old, new, kwargs, is_diff",
    [
        (None, None, {}, False),
        ("", "**x**", {"markdown": False}, False),
        (1, 2, {}, False),
        ("a" * 10, "b" * 9, {"threshold": 10}, True),
        ("a" * 9, "b" * 9, {"threshold": 10}, False),
        ("a" * 11, "b" * 11, {"threshold": 10}, True),
    ],
    ids=["U017-BB-04", "U017-BB-06", "U017-BB-07", "U017-BB-08", "U017-BB-09", "U017-BB-10"],
)
def test_render_diff_simple(old, new, kwargs, is_diff):
    res = render_diff(old, new, **kwargs)
    if is_diff:
        assert res["is_diff"] is True
    else:
        assert res == {"is_diff": False}
