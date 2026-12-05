"""V2-274 (CRUDView.get_form_kwargs) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.request.event, self.form_class
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
