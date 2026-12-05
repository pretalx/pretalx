"""V2-078 (markdown_engine) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `lines` của `BreaklessListPreprocessor.run(lines)`, Lời gọi `markdown_engine()`, `text` truyền vào `engine.reset().convert(text)` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from pretalx.common.templatetags.rich_text import markdown_engine


def test_V2_078_BB_01_engine_cached_and_extensions_registered():
    markdown_engine.cache_clear()
    e1 = markdown_engine()
    e2 = markdown_engine()
    assert e1 is e2
    assert "strikethrough" in e1.inlinePatterns
    assert "breakless_lists" in e1.preprocessors


def test_V2_078_BB_02_preprocessor_empty_lines():
    pp = markdown_engine().preprocessors["breakless_lists"]
    assert pp.run([]) == []


def test_V2_078_BB_03_preprocessor_paragraph_then_tight_list():
    pp = markdown_engine().preprocessors["breakless_lists"]
    assert pp.run(["Intro", "- a", "- b"]) == ["Intro", "", "- a", "- b"]


def test_V2_078_BB_04_preprocessor_blank_line_resets_list_state():
    pp = markdown_engine().preprocessors["breakless_lists"]
    assert pp.run(["- a", "   ", "1. b"]) == ["", "- a", "   ", "", "1. b"]


def test_V2_078_BB_05_preprocessor_plain_lines_unchanged():
    pp = markdown_engine().preprocessors["breakless_lists"]
    assert pp.run(["Hello", "World"]) == ["Hello", "World"]


def test_V2_078_BB_06_convert_strikethrough_and_breakless_list():
    engine = markdown_engine()
    html = engine.reset().convert("~~old~~\n- item1\n- item2")
    assert "<del>old</del>" in html
    assert "<ul>" in html
    assert "<li>item1</li>" in html
    assert "<li>item2</li>" in html
