# V2-169 (EventForm.clean_custom_domain) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.event.interfaces.forms import event as event_form_mod
from pretalx.event.interfaces.forms.event import EventForm

pytestmark = pytest.mark.unit


def test_c2_branch_unchanged(monkeypatch):
    # Phủ nhánh 1: L281->L282 (value == normalize(initial) Đúng)
    monkeypatch.setattr(event_form_mod, "normalize_custom_domain", lambda v: (v or "").lower())
    form = SimpleNamespace(
        cleaned_data={"custom_domain": "HTTPS://CONF.TEST"},
        initial={"custom_domain": "https://conf.test"},
    )
    assert EventForm.clean_custom_domain(form) == "https://conf.test"
    assert not hasattr(form, "custom_domain_warning")


def test_c2_branch_changed_not_pointing(monkeypatch):
    # Phủ nhánh 2: L281->L283 (Sai) và nhánh 3: L285->L286 (value and not points_to_site Đúng)
    monkeypatch.setattr(event_form_mod, "normalize_custom_domain", lambda v: v)
    monkeypatch.setattr(event_form_mod, "validate_custom_domain", lambda v: (v, "res"))
    monkeypatch.setattr(event_form_mod, "custom_domain_points_to_site", lambda v, r: False)
    form = SimpleNamespace(
        cleaned_data={"custom_domain": "https://a.test"},
        initial={"custom_domain": "https://b.test"},
    )
    assert EventForm.clean_custom_domain(form) == "https://a.test"
    assert hasattr(form, "custom_domain_warning")


def test_c2_branch_changed_pointing_or_empty(monkeypatch):
    # Phủ nhánh 2: L281->L283 (Sai) và nhánh 4: L285->L291 (Sai: points_to_site=True và value rỗng)
    monkeypatch.setattr(event_form_mod, "normalize_custom_domain", lambda v: v)
    monkeypatch.setattr(event_form_mod, "validate_custom_domain", lambda v: (v, "res"))
    monkeypatch.setattr(event_form_mod, "custom_domain_points_to_site", lambda v, r: True)

    form1 = SimpleNamespace(
        cleaned_data={"custom_domain": "https://ok.test"},
        initial={},
    )
    assert EventForm.clean_custom_domain(form1) == "https://ok.test"
    assert not hasattr(form1, "custom_domain_warning")

    form2 = SimpleNamespace(
        cleaned_data={"custom_domain": ""},
        initial={"custom_domain": "https://old.test"},
    )
    assert EventForm.clean_custom_domain(form2) == ""
    assert not hasattr(form2, "custom_domain_warning")
