"""V2-059 (render_diff) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): threshold
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): old_value/new_value, markdown, nội dung
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest
from pretalx.common.templatetags.rich_text import render_markdown
from pretalx.common.text.diff import detect_markdown, render_diff

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def test_V2_059_BB_01():
    res = render_diff("hello world", "hello there")
    assert res["is_diff"] is True
    assert "hello " in res["old_html"] and "<del>world</del>" in res["old_html"]
    assert "<ins>there</ins>" in res["new_html"]

def test_V2_059_BB_02():
    res = render_diff("line1\nold *x*", "line1\nnew *x*", threshold=5)
    assert res["is_diff"] is True
    assert "<p>" in res["old_html"] and "<em>" in res["old_html"]
    assert "<del>old</del>" in res["old_html"]
    assert "<ins>new</ins>" in res["new_html"]

def test_V2_059_BB_03():
    res = render_diff("a <b>", "a <c>", markdown=False)
    assert res["is_diff"] is True
    assert "&lt;b&gt;" in res["old_html"] and "&lt;c&gt;" in res["new_html"]
    assert "<b>" not in res["old_html"]

def test_V2_059_BB_05():
    res = render_diff(None, "**x**")
    assert res == {"is_diff": False, "new_html": render_markdown("**x**")}
    assert "<strong>x</strong>" in res["new_html"]

@pytest.mark.parametrize('old, new, kwargs, is_diff', [(None, None, {}, False), ('', '**x**', {'markdown': False}, False), (1, 2, {}, False)], ids=['V2-059-BB-04', 'V2-059-BB-06', 'V2-059-BB-07'])
def test_render_diff_simple(old, new, kwargs, is_diff):
    res = render_diff(old, new, **kwargs)
    if is_diff:
        assert res["is_diff"] is True
    else:
        assert res == {"is_diff": False}

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize('old, new, kwargs, is_diff', [('a' * 10, 'b' * 9, {'threshold': 10}, True), ('a' * 9, 'b' * 9, {'threshold': 10}, False), ('a' * 11, 'b' * 11, {'threshold': 10}, True)], ids=['V2-059-BB-08', 'V2-059-BB-09', 'V2-059-BB-10'])
def test_render_diff_simple_bva(old, new, kwargs, is_diff):
    res = render_diff(old, new, **kwargs)
    if is_diff:
        assert res["is_diff"] is True
    else:
        assert res == {"is_diff": False}
