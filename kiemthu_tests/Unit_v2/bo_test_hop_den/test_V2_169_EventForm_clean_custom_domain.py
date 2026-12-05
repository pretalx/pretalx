"""V2-169 (EventForm.clean_custom_domain) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.cleaned_data['custom_domain'] so với self.initial.get('custom_domain'), trạng thái trỏ DNS (custom_domain_points_to_site)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from django.conf import settings

from django.core.exceptions import ValidationError

from pretalx.event.interfaces.forms import event as event_form_mod

from pretalx.event.interfaces.forms.event import EventForm

pytestmark = pytest.mark.unit

def _norm(val):
    return (val or "").strip().rstrip("/") or None

def test_V2_169_BB_01(monkeypatch):
    validated = []
    monkeypatch.setattr(event_form_mod, "normalize_custom_domain", _norm)
    monkeypatch.setattr(
        event_form_mod, "validate_custom_domain", lambda v: validated.append(v) or (v, None)
    )
    form = SimpleNamespace(
        cleaned_data={"custom_domain": "https://conf.example.com"},
        initial={"custom_domain": "https://conf.example.com/"},
    )
    assert EventForm.clean_custom_domain(form) == "https://conf.example.com"
    assert validated == []
    assert not hasattr(form, "custom_domain_warning")

def test_V2_169_BB_02(monkeypatch):
    monkeypatch.setattr(event_form_mod, "normalize_custom_domain", _norm)
    monkeypatch.setattr(event_form_mod, "validate_custom_domain", lambda v: (v, {"ip": "1.2.3.4"}))
    monkeypatch.setattr(event_form_mod, "custom_domain_points_to_site", lambda v, r: True)
    form = SimpleNamespace(
        cleaned_data={"custom_domain": "https://new.example.com"},
        initial={},
    )
    assert EventForm.clean_custom_domain(form) == "https://new.example.com"
    assert not hasattr(form, "custom_domain_warning")

def test_V2_169_BB_03(monkeypatch):
    monkeypatch.setattr(event_form_mod, "normalize_custom_domain", _norm)
    monkeypatch.setattr(event_form_mod, "validate_custom_domain", lambda v: (v, {"ip": "9.9.9.9"}))
    monkeypatch.setattr(event_form_mod, "custom_domain_points_to_site", lambda v, r: False)
    form = SimpleNamespace(
        cleaned_data={"custom_domain": "https://unpointed.example.com"},
        initial={},
    )
    assert EventForm.clean_custom_domain(form) == "https://unpointed.example.com"
    assert hasattr(form, "custom_domain_warning")
    assert "https://unpointed.example.com" in str(form.custom_domain_warning)
    assert str(settings.SITE_HOST) in str(form.custom_domain_warning)

def test_V2_169_BB_04(monkeypatch):
    dns_called = []
    monkeypatch.setattr(event_form_mod, "normalize_custom_domain", _norm)
    monkeypatch.setattr(event_form_mod, "validate_custom_domain", lambda v: (v, None))
    monkeypatch.setattr(
        event_form_mod, "custom_domain_points_to_site", lambda v, r: dns_called.append(v) or False
    )
    form = SimpleNamespace(
        cleaned_data={"custom_domain": ""},
        initial={"custom_domain": "https://old.example.com"},
    )
    assert EventForm.clean_custom_domain(form) is None
    assert dns_called == []
    assert not hasattr(form, "custom_domain_warning")

def test_V2_169_BB_05(monkeypatch):
    monkeypatch.setattr(event_form_mod, "normalize_custom_domain", _norm)

    def raise_err(v):
        raise ValidationError("Invalid domain")

    monkeypatch.setattr(event_form_mod, "validate_custom_domain", raise_err)
    form = SimpleNamespace(
        cleaned_data={"custom_domain": "http://localhost"},
        initial={},
    )
    with pytest.raises(ValidationError):
        EventForm.clean_custom_domain(form)
