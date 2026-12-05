"""V2-087 (ComposeMailBaseView.get_form_kwargs) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `self.form_class.base_fields` & khóa khớp trong `self.request.GET` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

from types import SimpleNamespace

from pretalx.orga.views import mails as mails_views
from pretalx.orga.views.mails import ComposeMailBaseView


def _make_view(monkeypatch, get_params, base_fields):
    monkeypatch.setattr(
        ComposeMailBaseView.__bases__[0],
        "get_form_kwargs",
        lambda self: {},
        raising=False,
    )
    monkeypatch.setattr(mails_views, "get_send_mail_exceptions", lambda req: [])
    view = ComposeMailBaseView.__new__(ComposeMailBaseView)
    view.request = SimpleNamespace(event="EV", GET=dict(get_params))
    view.form_class = SimpleNamespace(base_fields=dict(base_fields))
    return view


def test_V2_087_BB_05_boundary_zero_base_fields(monkeypatch):
    view = _make_view(monkeypatch, get_params={"subject": "Hi"}, base_fields={})
    assert view.get_form_kwargs()["initial"] == {}


def test_V2_087_BB_06_near_boundary_one_base_field(monkeypatch):
    view = _make_view(
        monkeypatch, get_params={"subject": "Hi"}, base_fields={"subject": None}
    )
    assert view.get_form_kwargs()["initial"] == {"subject": "Hi"}


def test_V2_087_BB_07_near_boundary_two_base_fields_partial_match(monkeypatch):
    view = _make_view(
        monkeypatch,
        get_params={"subject": "Hi"},
        base_fields={"subject": None, "text": None},
    )
    assert view.get_form_kwargs()["initial"] == {"subject": "Hi"}
