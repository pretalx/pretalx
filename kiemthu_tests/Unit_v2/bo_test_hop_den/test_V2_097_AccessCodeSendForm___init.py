"""V2-097 (AccessCodeSendForm.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): instance.tracks.all(), instance.submission_types.all()
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): instance.valid_until, kwargs["initial"]
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from datetime import datetime
from types import SimpleNamespace
import pytest
from django import forms
from pretalx.submission.interfaces.forms import access_code as ac_module
from pretalx.submission.interfaces.forms.access_code import AccessCodeSendForm

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

@pytest.fixture
def form_stubs(monkeypatch):
    captured = {}

    def fake_super_init(self, *args, **kwargs):
        captured["args"] = args
        captured["kwargs"] = kwargs

    monkeypatch.setattr(forms.Form, "__init__", fake_super_init)
    monkeypatch.setattr(
        ac_module,
        "get_mail_context",
        lambda event, inviting_user, safe_extra_context: {
            "url": safe_extra_context["url"],
            "inviting_speaker": inviting_user.name,
        },
    )
    monkeypatch.setattr(ac_module, "truncate_subject", lambda s: f"TRUNC:{s}")
    monkeypatch.setattr(ac_module, "format_map", lambda tpl, ctx: tpl.format(**ctx))
    return captured

def _make_instance(*, tracks=(), submission_types=(), valid_until=None):
    return SimpleNamespace(
        event=SimpleNamespace(name="PyCon 2026"),
        tracks=SimpleNamespace(all=lambda: list(tracks)),
        submission_types=SimpleNamespace(all=lambda: list(submission_types)),
        valid_until=valid_until,
        urls=SimpleNamespace(cfp_url="https://example.com/cfp/CODE1"),
    )

def test_V2_097_BB_01_no_tracks_no_types_no_valid_until(form_stubs):
    inst = _make_instance()
    user = SimpleNamespace(name="Alice")

    AccessCodeSendForm(instance=inst, user=user)

    initial = form_stubs["kwargs"]["initial"]
    assert initial["subject"] == "TRUNC:Access code for the PyCon 2026 CfP"
    assert "It will allow you to submit a proposal to our CfP." in initial["text"]
    assert "track(s):" not in initial["text"]
    assert "session type(s):" not in initial["text"]
    assert "valid until" not in initial["text"]
    assert "https://example.com/cfp/CODE1" in initial["text"]
    assert "Alice" in initial["text"]

def test_V2_097_BB_02_tracks_only(form_stubs):
    inst = _make_instance(tracks=[SimpleNamespace(name="Security")])
    AccessCodeSendForm(instance=inst, user=SimpleNamespace(name="Bob"))

    text = form_stubs["kwargs"]["initial"]["text"]
    assert "track(s): Security." in text
    assert "session type(s):" not in text
    assert "It will allow you to submit a proposal to our CfP." not in text

def test_V2_097_BB_03_types_and_valid_until(form_stubs):
    inst = _make_instance(
        submission_types=[SimpleNamespace(name="Talk")],
        valid_until=datetime(2026, 6, 15, 14, 30, 0),
    )
    AccessCodeSendForm(instance=inst, user=SimpleNamespace(name="Bob"))

    text = form_stubs["kwargs"]["initial"]["text"]
    assert "session type(s): Talk." in text
    assert "This access code is valid until 2026-06-15 14:30." in text
    assert "It will allow you to submit a proposal to our CfP." not in text

def test_V2_097_BB_04_tracks_types_valid_until_and_existing_initial(form_stubs):
    inst = _make_instance(
        tracks=[SimpleNamespace(name="T1"), SimpleNamespace(name="T2")],
        submission_types=[SimpleNamespace(name="S1"), SimpleNamespace(name="S2")],
        valid_until=datetime(2026, 12, 31, 23, 59, 0),
    )
    AccessCodeSendForm(
        instance=inst,
        user=SimpleNamespace(name="Carol"),
        initial={"to": "user@example.com"},
    )

    initial = form_stubs["kwargs"]["initial"]
    assert initial["to"] == "user@example.com"
    assert "track(s): T1, T2." in initial["text"]
    assert "session type(s): S1, S2." in initial["text"]
    assert "This access code is valid until 2026-12-31 23:59." in initial["text"]
    assert "It will allow you to submit a proposal to our CfP." not in initial["text"]

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.fixture
def form_stubs_bva(monkeypatch):
    captured = {}

    def fake_super_init(self, *args, **kwargs):
        captured["kwargs"] = kwargs

    monkeypatch.setattr(forms.Form, "__init__", fake_super_init)
    monkeypatch.setattr(
        ac_module,
        "get_mail_context",
        lambda event, inviting_user, safe_extra_context: {
            "url": safe_extra_context["url"],
            "inviting_speaker": inviting_user.name,
        },
    )
    monkeypatch.setattr(ac_module, "truncate_subject", lambda s: s)
    monkeypatch.setattr(ac_module, "format_map", lambda tpl, ctx: tpl.format(**ctx))
    return captured

def _make_inst(tracks=(), types=()):
    return SimpleNamespace(
        event=SimpleNamespace(name="Conf"),
        tracks=SimpleNamespace(all=lambda: [SimpleNamespace(name=t) for t in tracks]),
        submission_types=SimpleNamespace(all=lambda: [SimpleNamespace(name=s) for s in types]),
        valid_until=None,
        urls=SimpleNamespace(cfp_url="https://example.com/u"),
    )

def test_V2_097_BB_05_tracks_0_types_0(form_stubs_bva):
    AccessCodeSendForm(instance=_make_inst([], []), user=SimpleNamespace(name="U"))
    text = form_stubs_bva["kwargs"]["initial"]["text"]
    assert "It will allow you to submit a proposal to our CfP." in text
    assert "track(s):" not in text
    assert "session type(s):" not in text

def test_V2_097_BB_06_tracks_1(form_stubs_bva):
    AccessCodeSendForm(instance=_make_inst(["A"], []), user=SimpleNamespace(name="U"))
    text = form_stubs_bva["kwargs"]["initial"]["text"]
    assert "track(s): A." in text

def test_V2_097_BB_07_tracks_2(form_stubs_bva):
    AccessCodeSendForm(instance=_make_inst(["A", "B"], []), user=SimpleNamespace(name="U"))
    text = form_stubs_bva["kwargs"]["initial"]["text"]
    assert "track(s): A, B." in text

def test_V2_097_BB_08_types_1(form_stubs_bva):
    AccessCodeSendForm(instance=_make_inst([], ["Talk"]), user=SimpleNamespace(name="U"))
    text = form_stubs_bva["kwargs"]["initial"]["text"]
    assert "session type(s): Talk." in text

def test_V2_097_BB_09_types_2(form_stubs_bva):
    AccessCodeSendForm(
        instance=_make_inst([], ["Talk", "Workshop"]), user=SimpleNamespace(name="U")
    )
    text = form_stubs_bva["kwargs"]["initial"]["text"]
    assert "session type(s): Talk, Workshop." in text
