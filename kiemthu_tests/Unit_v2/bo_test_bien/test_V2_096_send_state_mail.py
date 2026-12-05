"""V2-096 (send_state_mail) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `submission.sorted_speakers` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-096 (send_state_mail) — Bộ test Giá trị biên & Cận biên (BVA)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.submission.domain import submission as sub_module
from pretalx.submission.domain.submission import send_state_mail
from pretalx.submission.enums import SubmissionStates

pytestmark = pytest.mark.unit


@pytest.fixture
def mail_stubs(monkeypatch):
    by_role = MagicMock(return_value=SimpleNamespace(pk=1))
    render = MagicMock(return_value=SimpleNamespace(id="m"))
    save_draft = MagicMock()
    monkeypatch.setattr(sub_module, "mail_template_by_role", by_role)
    monkeypatch.setattr(sub_module, "render_template_to_mail", render)
    monkeypatch.setattr(sub_module, "save_draft", save_draft)
    monkeypatch.setattr(sub_module, "Recipient", lambda spk: spk)
    return SimpleNamespace(by_role=by_role, render=render, save_draft=save_draft)


def _make_sub(speakers):
    return SimpleNamespace(
        state=SubmissionStates.ACCEPTED,
        event=SimpleNamespace(slug="ev"),
        sorted_speakers=speakers,
        get_email_locale=lambda loc: loc,
    )


def test_V2_096_BB_06_zero_speakers(mail_stubs):
    send_state_mail(_make_sub([]))
    mail_stubs.by_role.assert_called_once()
    assert mail_stubs.render.call_count == 0
    assert mail_stubs.save_draft.call_count == 0


def test_V2_096_BB_07_one_speaker(mail_stubs):
    spk1 = SimpleNamespace(user_id=1, effective_locale="en")
    send_state_mail(_make_sub([spk1]))
    assert mail_stubs.render.call_count == 1
    assert mail_stubs.save_draft.call_count == 1


def test_V2_096_BB_08_two_speakers(mail_stubs):
    spk1 = SimpleNamespace(user_id=1, effective_locale="en")
    spk2 = SimpleNamespace(user_id=2, effective_locale="de")
    send_state_mail(_make_sub([spk1, spk2]))
    assert mail_stubs.render.call_count == 2
    assert mail_stubs.save_draft.call_count == 2
