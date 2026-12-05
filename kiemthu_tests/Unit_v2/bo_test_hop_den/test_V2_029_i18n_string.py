"""V2-029 (i18n_string) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): data, locales
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from contextlib import contextmanager
import pytest
from django.utils.translation import gettext_lazy
from i18nfield.strings import LazyI18nString
from pretalx.cfp.flow import utils as flow_utils
from pretalx.cfp.flow.utils import i18n_string

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

def test_V2_029_BB_01_lazy_i18n_string_returned_as_is():
    s = LazyI18nString({"en": "Hi"})
    res = i18n_string(s, ["en", "de"])
    assert res is s

def test_V2_029_BB_02_promise_converted_and_translated():
    res = i18n_string(gettext_lazy("Hello"), ["en", "de"])
    assert isinstance(res, LazyI18nString)
    assert res.data == {"en": "Hello", "de": "[de]Hello"}

def test_V2_029_BB_03_plain_string():
    res = i18n_string("Title", ["en", "fr"])
    assert isinstance(res, LazyI18nString)
    assert res.data == {"en": "Title", "fr": "[fr]Title"}

def test_V2_029_BB_04_dict_preserves_existing_and_does_not_mutate_input():
    src = {"en": "Hi", "de": "Hallo"}
    res = i18n_string(src, ["en", "de", "fr"])
    assert res.data == {"en": "Hi", "de": "Hallo", "fr": "[fr]Hi"}
    assert src == {"en": "Hi", "de": "Hallo"}

def test_V2_029_BB_05_non_str_non_dict_normalized_to_empty():
    res = i18n_string(None, ["en"])
    assert isinstance(res, LazyI18nString)
    assert res.data == {"en": ""}

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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
