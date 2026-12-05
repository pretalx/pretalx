"""V2-023 (AddSpeakerForm.clean) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): data['speaker'], data['email'], data['send_invite'], data['name'] & data['confirm_email_less'] (khi không có email)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest

from django import forms

from pretalx.orga.forms import submission as sub_forms

from pretalx.orga.forms.submission import AddSpeakerForm

pytestmark = pytest.mark.unit

class _FakeSpeakerProfile:
    def __init__(self, is_managed=False, effective_email=""):
        self.is_managed = is_managed
        self.effective_email = effective_email

class _StubForm(AddSpeakerForm):
    def __init__(self, cleaned_data):
        self.cleaned_data = dict(cleaned_data)
        self.added_errors = []
        self.validated_invite_calls = []

    def add_error(self, field, error):
        self.added_errors.append((field, str(error)))

    def _validate_invite_text(self, data):
        self.validated_invite_calls.append(data)

@pytest.fixture(autouse=True)
def _patch_deps(monkeypatch):
    monkeypatch.setattr(sub_forms, "SpeakerProfile", _FakeSpeakerProfile)
    monkeypatch.setattr(forms.Form, "clean", lambda self: self.cleaned_data)

def test_V2_023_BB_01_managed_speaker_no_email_send_invite():
    spk = _FakeSpeakerProfile(is_managed=True, effective_email="")
    f = _StubForm({"speaker": spk, "send_invite": True})
    res = f.clean()
    assert res is f.cleaned_data
    assert len(f.added_errors) == 1
    assert f.added_errors[0][0] == "send_invite"
    assert not f.validated_invite_calls

def test_V2_023_BB_02_managed_speaker_with_email_send_invite():
    spk = _FakeSpeakerProfile(is_managed=True, effective_email="a@b.com")
    f = _StubForm({"speaker": spk, "send_invite": True})
    res = f.clean()
    assert res is f.cleaned_data
    assert not f.added_errors
    assert len(f.validated_invite_calls) == 1

def test_V2_023_BB_03_unmanaged_speaker_no_invite():
    spk = _FakeSpeakerProfile(is_managed=False, effective_email="")
    f = _StubForm({"speaker": spk, "send_invite": False})
    res = f.clean()
    assert res is f.cleaned_data
    assert not f.added_errors
    assert not f.validated_invite_calls

def test_V2_023_BB_04_speaker_email_string_with_invite():
    f = _StubForm({"speaker": "new@b.com", "send_invite": True})
    res = f.clean()
    assert res["email"] == "new@b.com"
    assert not f.added_errors
    assert len(f.validated_invite_calls) == 1

def test_V2_023_BB_05_email_without_invite():
    f = _StubForm({"speaker": None, "email": "e@b.com", "send_invite": False})
    res = f.clean()
    assert res["email"] == "e@b.com"
    assert not f.added_errors
    assert not f.validated_invite_calls

def test_V2_023_BB_06_name_without_email_unconfirmed():
    f = _StubForm({"speaker": None, "email": "", "name": "Alice", "confirm_email_less": False})
    res = f.clean()
    assert res is f.cleaned_data
    assert len(f.added_errors) == 1
    assert f.added_errors[0][0] == "confirm_email_less"

def test_V2_023_BB_07_name_without_email_confirmed():
    f = _StubForm({"speaker": None, "email": "", "name": "Alice", "confirm_email_less": True})
    res = f.clean()
    assert res is f.cleaned_data
    assert not f.added_errors
