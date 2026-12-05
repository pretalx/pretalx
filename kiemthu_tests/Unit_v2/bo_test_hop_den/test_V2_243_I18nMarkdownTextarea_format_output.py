"""V2-243 (I18nMarkdownTextarea.format_output) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): rendered_widgets
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): id_
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.common.forms.widgets import I18nMarkdownTextarea

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def test_v2_243_bb_01_single_widget_plain_id():
    self_stub = SimpleNamespace()
    result = I18nMarkdownTextarea.format_output(
        self_stub, ["<textarea>en</textarea>"], "id_bio"
    )
    assert (
        result
        == '<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id="id_bio"><textarea>en</textarea></div>'
    )

def test_v2_243_bb_02_multiple_widgets_plain_id():
    self_stub = SimpleNamespace()
    result = I18nMarkdownTextarea.format_output(
        self_stub, ["<textarea>en</textarea>", "<textarea>de</textarea>"], "id_bio"
    )
    assert (
        result
        == '<div class="i18n-form-group i18n-markdown-group" id="id_bio"><textarea>en</textarea><textarea>de</textarea></div>'
    )

def test_v2_243_bb_03_id_html_escaped():
    self_stub = SimpleNamespace()
    result = I18nMarkdownTextarea.format_output(
        self_stub, ["<textarea>en</textarea>"], 'id_"x"<y>&z'
    )
    assert (
        result
        == '<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id="id_&quot;x&quot;&lt;y&gt;&amp;z"><textarea>en</textarea></div>'
    )

def test_v2_243_bb_04_empty_widgets_empty_id():
    self_stub = SimpleNamespace()
    result = I18nMarkdownTextarea.format_output(self_stub, [], "")
    assert (
        result
        == '<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id=""></div>'
    )

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_v2_243_bb_05_boundary_zero_widgets():
    self_stub = SimpleNamespace()
    result = I18nMarkdownTextarea.format_output(self_stub, [], "id_a")
    assert (
        result
        == '<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id="id_a"></div>'
    )

def test_v2_243_bb_06_boundary_one_widget():
    self_stub = SimpleNamespace()
    result = I18nMarkdownTextarea.format_output(self_stub, ["<w1/>"], "id_a")
    assert (
        result
        == '<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id="id_a"><w1/></div>'
    )

def test_v2_243_bb_07_near_boundary_two_widgets():
    self_stub = SimpleNamespace()
    result = I18nMarkdownTextarea.format_output(self_stub, ["<w1/>", "<w2/>"], "id_a")
    assert (
        result
        == '<div class="i18n-form-group i18n-markdown-group" id="id_a"><w1/><w2/></div>'
    )
