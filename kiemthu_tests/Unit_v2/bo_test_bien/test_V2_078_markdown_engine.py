"""V2-078 (markdown_engine) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `lines` của `BreaklessListPreprocessor.run(lines)` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

from pretalx.common.templatetags.rich_text import markdown_engine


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
