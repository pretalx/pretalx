"""V2-082 (MailTemplateForm.grouped_placeholders) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `placeholders` (từ `self.get_valid_placeholders(ignore_data=True)`), `placeholder.required_context` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

from types import SimpleNamespace

from pretalx.mail.interfaces.forms.template import MailTemplateForm


def _ph(required_context, sample="ok"):
    return SimpleNamespace(
        is_visible=True,
        required_context=list(required_context),
        render_sample=lambda event: sample,
    )


def _form(placeholders):
    return SimpleNamespace(
        event="EV",
        get_valid_placeholders=lambda ignore_data=True: placeholders,
    )


def test_V2_082_BB_06_boundary_zero_placeholders():
    res = MailTemplateForm.grouped_placeholders.func(_form({}))
    assert dict(res) == {}


def test_V2_082_BB_07_near_boundary_one_placeholder():
    p1 = _ph(["user"])
    res = MailTemplateForm.grouped_placeholders.func(_form({"a": p1}))
    assert dict(res) == {"user": [p1]}


def test_V2_082_BB_08_near_boundary_two_placeholders():
    p1 = _ph(["submission"])
    p2 = _ph(["submission"])
    res = MailTemplateForm.grouped_placeholders.func(_form({"a": p1, "b": p2}))
    assert dict(res) == {"submission": [p1, p2]}


def test_V2_082_BB_09_boundary_empty_required_context():
    p1 = _ph([])
    res = MailTemplateForm.grouped_placeholders.func(_form({"a": p1}))
    assert dict(res) == {"other": [p1]}


def test_V2_082_BB_10_near_boundary_single_required_context():
    p1 = _ph(["slot"])
    res = MailTemplateForm.grouped_placeholders.func(_form({"a": p1}))
    assert dict(res) == {"slot": [p1]}
