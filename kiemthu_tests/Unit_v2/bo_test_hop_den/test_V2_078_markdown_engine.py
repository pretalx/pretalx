"""V2-078 (markdown_engine) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): lines của BreaklessListPreprocessor.run(lines), `lines` của `BreaklessListPreprocessor.run(lines)`
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Lời gọi markdown_engine(), text truyền vào engine.reset().convert(text), Lời gọi `markdown_engine()`, `text` truyền vào `engine.reset().convert(text)`
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from pretalx.common.templatetags.rich_text import markdown_engine

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_078_BB_07_boundary_zero_lines():
    pp = markdown_engine().preprocessors["breakless_lists"]
    assert pp.run([]) == []

def test_V2_078_BB_08_near_boundary_one_list_line():
    pp = markdown_engine().preprocessors["breakless_lists"]
    assert pp.run(["- a"]) == ["", "- a"]

def test_V2_078_BB_09_near_boundary_two_list_lines():
    pp = markdown_engine().preprocessors["breakless_lists"]
    assert pp.run(["- a", "- b"]) == ["", "- a", "- b"]

def test_V2_078_BB_10_boundary_zero_leading_spaces():
    pp = markdown_engine().preprocessors["breakless_lists"]
    assert pp.run(["Intro", "- a"]) == ["Intro", "", "- a"]

def test_V2_078_BB_11_boundary_three_leading_spaces():
    pp = markdown_engine().preprocessors["breakless_lists"]
    assert pp.run(["Intro", "   - a"]) == ["Intro", "", "   - a"]

def test_V2_078_BB_12_near_boundary_four_leading_spaces():
    pp = markdown_engine().preprocessors["breakless_lists"]
    assert pp.run(["Intro", "    - a"]) == ["Intro", "    - a"]

def test_V2_078_BB_13_near_boundary_one_leading_space():
    pp = markdown_engine().preprocessors["breakless_lists"]
    assert pp.run(["Intro", " - a"]) == ["Intro", "", " - a"]

def test_V2_078_BB_14_near_boundary_two_leading_spaces():
    pp = markdown_engine().preprocessors["breakless_lists"]
    assert pp.run(["Intro", "  - a"]) == ["Intro", "", "  - a"]
