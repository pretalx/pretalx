# V2-029 (i18n_string) — Bộ test Hộp trắng (C2)
from contextlib import contextmanager

import pytest
from django.utils.translation import gettext_lazy
from i18nfield.strings import LazyI18nString

from pretalx.cfp.flow import utils as flow_utils
from pretalx.cfp.flow.utils import i18n_string

pytestmark = pytest.mark.unit


@pytest.fixture(autouse=True)
def _patch_language_and_gettext(monkeypatch):
    state = {"lang": "en"}

    @contextmanager
    def _fake_lang(code):
        prev = state["lang"]
        state["lang"] = code
        try:
            yield
        finally:
            state["lang"] = prev

    monkeypatch.setattr(flow_utils, "language", _fake_lang)
    monkeypatch.setattr(flow_utils, "gettext", lambda s: f"[{state['lang']}]{s}")


def test_c2_L51_true_lazy_i18n_string():
    """Phủ nhánh: L51->L52 (Đúng)."""
    s = LazyI18nString({"en": "X"})
    assert i18n_string(s, ["de"]) is s


def test_c2_L51_false_L55_true_L57_true_L63_loop_L64_true_and_false():
    """Phủ nhánh: L51->L53 (Sai), L55->L56 (Đúng), L57->L58 (Đúng),
    L63->L64 (lặp), L63->L67 (thoát), L64->L65 (Đúng), L64->L63 (Sai)."""
    res = i18n_string(gettext_lazy("Hello"), ["en", "de"])
    assert res.data == {"en": "Hello", "de": "[de]Hello"}


def test_c2_L55_false_L57_false_L59_true_L63_exit_zero():
    """Phủ nhánh: L55->L57 (Sai), L57->L59 (Sai), L59->L60 (Đúng), L63->L67 (thoát 0 lần)."""
    res = i18n_string(123, [])
    assert res.data == {"en": ""}


def test_c2_L55_false_L57_false_L59_false_dict_with_existing_and_missing():
    """Phủ nhánh: L55->L57 (Sai), L57->L59 (Sai), L59->L61 (Sai), L64->L63 (Sai), L64->L65 (Đúng)."""
    res = i18n_string({"en": "Hi", "de": "Hallo"}, ["de", "fr"])
    assert res.data == {"en": "Hi", "de": "Hallo", "fr": "[fr]Hi"}
