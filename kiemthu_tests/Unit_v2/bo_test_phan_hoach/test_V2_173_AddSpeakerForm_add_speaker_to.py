"""V2-173 (AddSpeakerForm.add_speaker_to) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.has_speaker_data`, `speaker.user_id` (từ `self._resolve_speaker(user)`), `self.cleaned_data.get("locale")` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-173 (AddSpeakerForm.add_speaker_to) — Bộ test Phân hoạch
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
