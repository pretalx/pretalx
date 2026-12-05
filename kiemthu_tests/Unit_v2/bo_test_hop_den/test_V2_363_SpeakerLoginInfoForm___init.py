"""V2-363 (SpeakerLoginInfoForm.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): kwargs["initial"], self.fields["email"].disabled, contact_email.widget.attrs
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.person.interfaces.forms.auth import LoginInfoForm, SpeakerLoginInfoForm

pytestmark = pytest.mark.unit

def _stub_parent_init(monkeypatch, *, email_disabled=False, contact_attrs=None):
    captured = {}

    def fake_init(self, *args, user=None, **kwargs):
        captured["args"] = args
        captured["user"] = user
        captured["kwargs"] = kwargs
        self.user = user
        self.fields = {
            "email": SimpleNamespace(disabled=email_disabled, help_text="orig"),
            "old_password": SimpleNamespace(required=True, help_text=""),
            "contact_email": SimpleNamespace(
                widget=SimpleNamespace(attrs=dict(contact_attrs or {})),
                help_text="",
            ),
        }

    monkeypatch.setattr(LoginInfoForm, "__init__", fake_init)
    return captured

def test_V2_363_BB_01(monkeypatch):
    captured = _stub_parent_init(monkeypatch, email_disabled=False, contact_attrs={})
    event = SimpleNamespace(slug="ev1")
    user = SimpleNamespace(email="acct@ex.com")
    speaker = SimpleNamespace(email="contact@ex.com", user=user, event=event)

    form = SpeakerLoginInfoForm(speaker=speaker)

    assert form.speaker is speaker
    assert captured["user"] is user
    assert captured["kwargs"]["initial"]["contact_email"] == "contact@ex.com"
    assert form.email_change_context == {"event": event, "orga": False}
    assert "Used to log in and for password resets." in str(form.fields["email"].help_text)
    assert form.fields["old_password"].required is False
    assert "Your old password is only required" in str(form.fields["old_password"].help_text)
    assert form.fields["contact_email"].widget.attrs["placeholder"] == "acct@ex.com"
    assert "acct@ex.com" in str(form.fields["contact_email"].help_text)

def test_V2_363_BB_02(monkeypatch):
    captured = _stub_parent_init(
        monkeypatch,
        email_disabled=True,
        contact_attrs={"placeholder": "custom@ex.com"},
    )
    event = SimpleNamespace(slug="ev1")
    user = SimpleNamespace(email="acct@ex.com")
    speaker = SimpleNamespace(email="contact@ex.com", user=user, event=event)

    form = SpeakerLoginInfoForm(
        speaker=speaker, initial={"contact_email": "override@ex.com"}
    )

    assert captured["kwargs"]["initial"]["contact_email"] == "override@ex.com"
    assert form.fields["email"].help_text == "orig"
    assert form.fields["old_password"].required is False
    assert form.fields["contact_email"].widget.attrs["placeholder"] == "custom@ex.com"
