"""V2-059 (render_diff) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: threshold, old_value/new_value, markdown, nội dung (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U017 (render_diff) — Bộ test Phân hoạch
import pytest
from pretalx.common.templatetags.rich_text import render_markdown
from pretalx.common.text.diff import detect_markdown, render_diff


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


@pytest.mark.parametrize('old, new, kwargs, is_diff', [(None, None, {}, False), ('', '**x**', {'markdown': False}, False), (1, 2, {}, False)], ids=['U017-BB-04', 'U017-BB-06', 'U017-BB-07'])
def test_render_diff_simple(old, new, kwargs, is_diff):
    res = render_diff(old, new, **kwargs)
    if is_diff:
        assert res["is_diff"] is True
    else:
        assert res == {"is_diff": False}
