"""V2-243 (I18nMarkdownTextarea.format_output) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `rendered_widgets`, `id_` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-243 (I18nMarkdownTextarea.format_output) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from pretalx.common.forms.widgets import I18nMarkdownTextarea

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
