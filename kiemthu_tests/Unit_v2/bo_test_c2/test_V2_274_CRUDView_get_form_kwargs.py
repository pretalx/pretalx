# V2-274 (CRUDView.get_form_kwargs) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.common.forms.mixins import PretalxI18nModelForm
from pretalx.common.views.generic import CRUDView

pytestmark = pytest.mark.unit


class _I18nSubForm(PretalxI18nModelForm):
    pass


class _OtherForm:
    pass


def test_c2_branch_L432_L433_adds_locales_and_event():
    event = SimpleNamespace(locales=["en"])
    view = SimpleNamespace(
        request=SimpleNamespace(event=event),
        form_class=_I18nSubForm,
    )
    assert CRUDView.get_form_kwargs(view) == {"locales": ["en"], "event": event}


def test_c2_branch_L432_L435_returns_empty_dict():
    view = SimpleNamespace(
        request=SimpleNamespace(event=None),
        form_class=_OtherForm,
    )
    assert CRUDView.get_form_kwargs(view) == {}
