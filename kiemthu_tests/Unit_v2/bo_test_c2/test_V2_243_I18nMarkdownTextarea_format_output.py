# V2-243 (I18nMarkdownTextarea.format_output) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.forms.widgets import I18nMarkdownTextarea

pytestmark = pytest.mark.unit


def test_v2_243_c2_branch_true_len_le_1():
    """Phủ nhánh 1: L279→L280 (Đúng: len(rendered_widgets) <= 1)."""
    result = I18nMarkdownTextarea.format_output(
        SimpleNamespace(), ["<textarea>en</textarea>"], "id_1"
    )
    assert "i18n-form-single-language" in result
    assert (
        result
        == '<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id="id_1"><textarea>en</textarea></div>'
    )


def test_v2_243_c2_branch_false_len_gt_1():
    """Phủ nhánh 2: L279→L281 (Sai: len(rendered_widgets) > 1)."""
    result = I18nMarkdownTextarea.format_output(
        SimpleNamespace(), ["<textarea>en</textarea>", "<textarea>vi</textarea>"], "id_2"
    )
    assert "i18n-form-single-language" not in result
    assert (
        result
        == '<div class="i18n-form-group i18n-markdown-group" id="id_2"><textarea>en</textarea><textarea>vi</textarea></div>'
    )
