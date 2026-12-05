"""V2-243 (I18nMarkdownTextarea.format_output) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `rendered_widgets` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-243 (I18nMarkdownTextarea.format_output) — Bộ test Biên & Cận biên
from types import SimpleNamespace
import pytest
from pretalx.common.forms.widgets import I18nMarkdownTextarea

pytestmark = pytest.mark.unit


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
