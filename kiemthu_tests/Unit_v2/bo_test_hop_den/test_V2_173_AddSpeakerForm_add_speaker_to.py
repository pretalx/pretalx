"""V2-173 (AddSpeakerForm.add_speaker_to) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.has_speaker_data, speaker.user_id (từ self._resolve_speaker(user)), self.cleaned_data.get('locale')
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.orga.forms import submission as sub_forms

from pretalx.orga.forms.submission import AddSpeakerForm

pytestmark = pytest.mark.unit

def _make_form(*, has_data=True, speaker=None, cleaned_data=None):
    invites = []
    form = SimpleNamespace(
        has_speaker_data=has_data,
        cleaned_data=cleaned_data if cleaned_data is not None else {},
        _resolve_speaker=lambda user: speaker,
        _send_invite_if_requested=lambda spk, **kw: invites.append((spk, kw)),
        invites=invites,
    )
    return form

def test_V2_173_BB_01(monkeypatch):
    added = []
    monkeypatch.setattr(sub_forms, "add_speaker", lambda *a, **kw: added.append((a, kw)))
    form = _make_form(has_data=False)
    assert AddSpeakerForm.add_speaker_to(form, SimpleNamespace(pk=1), user=SimpleNamespace(pk=2)) is None
    assert added == []

def test_V2_173_BB_02(monkeypatch):
    added, notified = [], []
    monkeypatch.setattr(sub_forms, "add_speaker", lambda *a, **kw: added.append((a, kw)))
    monkeypatch.setattr(sub_forms, "notify_speaker_added", lambda *a, **kw: notified.append((a, kw)))
    spk = SimpleNamespace(user_id=10)
    sub = SimpleNamespace(pk=1)
    user = SimpleNamespace(pk=2)
    form = _make_form(has_data=True, speaker=spk, cleaned_data={"locale": "de"})
    res = AddSpeakerForm.add_speaker_to(form, sub, user=user)
    assert res is spk
    assert added == [((sub, spk), {"log_user": user})]
    assert notified == [((sub, spk), {"locale": "de"})]
    assert form.invites == []

def test_V2_173_BB_03(monkeypatch):
    added, notified = [], []
    monkeypatch.setattr(sub_forms, "add_speaker", lambda *a, **kw: added.append((a, kw)))
    monkeypatch.setattr(sub_forms, "notify_speaker_added", lambda *a, **kw: notified.append((a, kw)))
    spk = SimpleNamespace(user_id=11)
    sub = SimpleNamespace(pk=1)
    form = _make_form(has_data=True, speaker=spk, cleaned_data={"locale": ""})
    res = AddSpeakerForm.add_speaker_to(form, sub)
    assert res is spk
    assert added == [((sub, spk), {"log_user": None})]
    assert notified == [((sub, spk), {"locale": None})]

def test_V2_173_BB_04(monkeypatch):
    added, notified = [], []
    monkeypatch.setattr(sub_forms, "add_speaker", lambda *a, **kw: added.append((a, kw)))
    monkeypatch.setattr(sub_forms, "notify_speaker_added", lambda *a, **kw: notified.append((a, kw)))
    spk = SimpleNamespace(user_id=None)
    sub = SimpleNamespace(pk=1)
    user = SimpleNamespace(pk=3)
    form = _make_form(has_data=True, speaker=spk, cleaned_data={})
    res = AddSpeakerForm.add_speaker_to(form, sub, user=user)
    assert res is spk
    assert added == [((sub, spk), {"log_user": user})]
    assert notified == []
    assert form.invites == [(spk, {"submission": sub, "user": user})]
