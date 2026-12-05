"""V2-364 (SpeakerLoginInfoForm.save) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.changed_data, self.cleaned_data.get("contact_email")
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from django.db import transaction

from pretalx.person.interfaces.forms import auth as auth_forms

from pretalx.person.interfaces.forms.auth import LoginInfoForm, SpeakerLoginInfoForm

pytestmark = pytest.mark.unit

def _stub_deps(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *args: None)
    parent_calls = []
    apply_mock = MagicMock()
    monkeypatch.setattr(LoginInfoForm, "save", lambda self: parent_calls.append(self))
    monkeypatch.setattr(auth_forms, "apply_speaker_profile_changes", apply_mock)
    return parent_calls, apply_mock

def _make_form(changed_data, cleaned_data, old_email="old@ex.com"):
    form = object.__new__(SpeakerLoginInfoForm)
    form.__dict__["changed_data"] = list(changed_data)
    form.cleaned_data = dict(cleaned_data)
    form.speaker = SimpleNamespace(email=old_email, save=MagicMock())
    return form

def test_V2_364_BB_01(monkeypatch):
    parent_calls, apply_mock = _stub_deps(monkeypatch)
    form = _make_form(["contact_email"], {"contact_email": "new@ex.com"})

    form.save()

    assert parent_calls == [form]
    assert form.speaker.email == "new@ex.com"
    form.speaker.save.assert_called_once_with(update_fields=["email"])
    apply_mock.assert_called_once_with(
        form.speaker, ["email"], old_email="old@ex.com"
    )

def test_V2_364_BB_02(monkeypatch):
    parent_calls, apply_mock = _stub_deps(monkeypatch)
    form = _make_form(["contact_email"], {"contact_email": ""})

    form.save()

    assert parent_calls == [form]
    assert form.speaker.email is None
    form.speaker.save.assert_called_once_with(update_fields=["email"])
    apply_mock.assert_called_once_with(
        form.speaker, ["email"], old_email="old@ex.com"
    )

def test_V2_364_BB_03(monkeypatch):
    parent_calls, apply_mock = _stub_deps(monkeypatch)
    form = _make_form(["email"], {"email": "u@ex.com"})

    form.save()

    assert parent_calls == [form]
    assert form.speaker.email == "old@ex.com"
    form.speaker.save.assert_not_called()
    apply_mock.assert_not_called()
