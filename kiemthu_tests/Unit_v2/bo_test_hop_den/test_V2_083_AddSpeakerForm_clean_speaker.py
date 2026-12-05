"""V2-083 (AddSpeakerForm.clean_speaker) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.cleaned_data.get("speaker"), self.standalone, Kết quả tra cứu SpeakerProfile (khi profile: và standalone=False)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from django import forms

from pretalx.orga.forms import submission as submission_forms

from pretalx.orga.forms.submission import AddSpeakerForm

def _stub_profile_manager(monkeypatch, result):
    captured = {}

    class FakeQS:
        def select_related(self, *args):
            captured["select_related"] = args
            return self

        def first(self):
            return result

    class FakeManager:
        def filter(self, **kwargs):
            captured["filter"] = kwargs
            return FakeQS()

    monkeypatch.setattr(submission_forms.SpeakerProfile, "objects", FakeManager())
    return captured

def test_V2_083_BB_01_blank_or_whitespace_returns_none():
    form = SimpleNamespace(cleaned_data={"speaker": "   "}, standalone=False, event="EV")
    assert AddSpeakerForm.clean_speaker(form) is None

def test_V2_083_BB_02_profile_prefix_in_standalone_raises():
    form = SimpleNamespace(
        cleaned_data={"speaker": "profile:ABC123"},
        standalone=True,
        event="EV",
    )
    with pytest.raises(forms.ValidationError, match="This speaker already exists."):
        AddSpeakerForm.clean_speaker(form)

def test_V2_083_BB_03_profile_prefix_found_returns_profile(monkeypatch):
    fake_profile = SimpleNamespace(code="ABC123")
    captured = _stub_profile_manager(monkeypatch, fake_profile)
    form = SimpleNamespace(
        cleaned_data={"speaker": "  profile:ABC123  "},
        standalone=False,
        event="EV1",
    )
    assert AddSpeakerForm.clean_speaker(form) is fake_profile
    assert captured["filter"] == {"event": "EV1", "code__iexact": "ABC123"}

def test_V2_083_BB_04_profile_prefix_not_found_raises(monkeypatch):
    _stub_profile_manager(monkeypatch, None)
    form = SimpleNamespace(
        cleaned_data={"speaker": "profile:MISSING"},
        standalone=False,
        event="EV1",
    )
    with pytest.raises(
        forms.ValidationError,
        match=r"This speaker profile does not exist \(anymore\)\.",
    ):
        AddSpeakerForm.clean_speaker(form)

def test_V2_083_BB_05_valid_email_returns_cleaned_email():
    form = SimpleNamespace(
        cleaned_data={"speaker": "  alice@example.com  "},
        standalone=True,
        event="EV1",
    )
    assert AddSpeakerForm.clean_speaker(form) == "alice@example.com"

def test_V2_083_BB_06_invalid_email_raises_validation_error():
    form = SimpleNamespace(
        cleaned_data={"speaker": "invalid-email"},
        standalone=False,
        event="EV1",
    )
    with pytest.raises(forms.ValidationError):
        AddSpeakerForm.clean_speaker(form)
