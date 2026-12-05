"""V2-170 (send_outbox_mails) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `mail_pks` (số mail `DRAFT` khớp trong `event.queued_mails`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-170 (send_outbox_mails) — Bộ test Biên & Cận biên
from types import SimpleNamespace
import pytest
from pretalx.mail.domain import queue as queue_domain

pytestmark = pytest.mark.unit


def _make_event(mails):
    return SimpleNamespace(
        queued_mails=SimpleNamespace(
            filter=lambda **kw: SimpleNamespace(select_related=lambda *a: list(mails))
        )
    )


def test_V2_170_BB_05(monkeypatch):
    sent, prog = [], []
    monkeypatch.setattr(queue_domain, "send_draft", lambda m, requestor=None: sent.append(m.pk))
    ev = _make_event([])
    assert queue_domain.send_outbox_mails(
        event=ev, mail_pks=[], progress=lambda c, t: prog.append((c, t))
    ) == {"count": 0}
    assert sent == []
    assert prog == []


def test_V2_170_BB_06(monkeypatch):
    sent, prog = [], []
    monkeypatch.setattr(queue_domain, "send_draft", lambda m, requestor=None: sent.append(m.pk))
    ev = _make_event([SimpleNamespace(pk=1)])
    assert queue_domain.send_outbox_mails(
        event=ev, mail_pks=[1], progress=lambda c, t: prog.append((c, t))
    ) == {"count": 1}
    assert sent == [1]
    assert prog == [(1, 1)]


def test_V2_170_BB_07(monkeypatch):
    sent, prog = [], []
    monkeypatch.setattr(queue_domain, "send_draft", lambda m, requestor=None: sent.append(m.pk))
    ev = _make_event([SimpleNamespace(pk=1), SimpleNamespace(pk=2)])
    assert queue_domain.send_outbox_mails(
        event=ev, mail_pks=[1, 2], progress=lambda c, t: prog.append((c, t))
    ) == {"count": 2}
    assert sent == [1, 2]
    assert prog == [(1, 2), (2, 2)]
