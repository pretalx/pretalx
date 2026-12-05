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
