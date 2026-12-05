# V2-029 (i18n_string) — Bộ test Biên & Cận biên
from contextlib import contextmanager

import pytest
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


def test_V2_029_BB_06_locales_len_0():
    res = i18n_string("Hi", [])
    assert isinstance(res, LazyI18nString)
    assert res.data == {"en": "Hi"}


def test_V2_029_BB_07_locales_len_1():
    res = i18n_string("Hi", ["de"])
    assert res.data == {"en": "Hi", "de": "[de]Hi"}


def test_V2_029_BB_08_str_len_0():
    res = i18n_string("", ["de"])
    assert res.data == {"en": "", "de": "[de]"}


def test_V2_029_BB_09_str_len_1():
    res = i18n_string("a", ["de"])
    assert res.data == {"en": "a", "de": "[de]a"}
