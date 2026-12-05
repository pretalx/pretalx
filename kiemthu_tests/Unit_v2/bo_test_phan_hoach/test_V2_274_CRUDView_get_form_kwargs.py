"""V2-274 (CRUDView.get_form_kwargs) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: self.request.event, self.form_class (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-274 (CRUDView.get_form_kwargs) — Bộ test Phân hoạch
from types import SimpleNamespace

import pytest

from pretalx.common.forms.mixins import PretalxI18nModelForm
from pretalx.common.views.generic import CRUDView


class _DummyI18nForm(PretalxI18nModelForm):
    pass


class _DummyPlainForm:
    pass


def test_V2_274_BB_01_event_and_i18n_form():
    event = SimpleNamespace(locales=["en", "de"])
    view = SimpleNamespace(
        request=SimpleNamespace(event=event),
        form_class=_DummyI18nForm,
    )
    assert CRUDView.get_form_kwargs(view) == {
        "locales": ["en", "de"],
        "event": event,
    }


def test_V2_274_BB_02_no_event_returns_empty():
    view = SimpleNamespace(
        request=SimpleNamespace(),
        form_class=_DummyI18nForm,
    )
    assert CRUDView.get_form_kwargs(view) == {}


def test_V2_274_BB_03_non_i18n_form_returns_empty():
    event = SimpleNamespace(locales=["en"])
    view = SimpleNamespace(
        request=SimpleNamespace(event=event),
        form_class=_DummyPlainForm,
    )
    assert CRUDView.get_form_kwargs(view) == {}


def test_V2_274_BB_04_invalid_form_class_raises_type_error():
    event = SimpleNamespace(locales=["en"])
    view = SimpleNamespace(
        request=SimpleNamespace(event=event),
        form_class=None,
    )
    with pytest.raises(TypeError):
        CRUDView.get_form_kwargs(view)
