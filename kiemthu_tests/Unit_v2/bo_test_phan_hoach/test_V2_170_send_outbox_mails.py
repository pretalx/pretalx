"""V2-170 (send_outbox_mails) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `mail_pks` (số mail `DRAFT` khớp trong `event.queued_mails`), `progress`, `requestor` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-170 (send_outbox_mails) — Bộ test Phân hoạch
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


def test_V2_170_BB_01(monkeypatch):
    sent = []
    monkeypatch.setattr(queue_domain, "send_draft", lambda m, requestor=None: sent.append(m))
    ev = _make_event([])
    assert queue_domain.send_outbox_mails(event=ev, mail_pks=[]) == {"count": 0}
    assert sent == []


def test_V2_170_BB_02(monkeypatch):
    sent = []
    prog = []
    monkeypatch.setattr(
        queue_domain, "send_draft", lambda m, requestor=None: sent.append((m.pk, requestor))
    )
    m1, m2 = SimpleNamespace(pk=1), SimpleNamespace(pk=2)
    user = SimpleNamespace(pk=99)
    ev = _make_event([m1, m2])
    res = queue_domain.send_outbox_mails(
        event=ev, mail_pks=[1, 2], requestor=user, progress=lambda c, t: prog.append((c, t))
    )
    assert res == {"count": 2}
    assert sent == [(1, user), (2, user)]
    assert prog == [(1, 2), (2, 2)]


def test_V2_170_BB_03(monkeypatch):
    sent = []
    logged = []
    prog = []

    def fake_send(m, requestor=None):
        if m.pk == 10:
            raise RuntimeError("smtp down")
        sent.append(m.pk)

    monkeypatch.setattr(queue_domain, "send_draft", fake_send)
    monkeypatch.setattr(queue_domain.logger, "exception", lambda msg, pk: logged.append((msg, pk)))
    m1, m2 = SimpleNamespace(pk=10), SimpleNamespace(pk=11)
    ev = _make_event([m1, m2])
    res = queue_domain.send_outbox_mails(
        event=ev, mail_pks=[10, 11], progress=lambda c, t: prog.append((c, t))
    )
    assert res == {"count": 2}
    assert logged == [("Failed to send mail %d", 10)]
    assert sent == [11]
    assert prog == [(1, 2), (2, 2)]


def test_V2_170_BB_04(monkeypatch):
    sent = []
    monkeypatch.setattr(
        queue_domain, "send_draft", lambda m, requestor=None: sent.append((m.pk, requestor))
    )
    m5 = SimpleNamespace(pk=5)
    ev = _make_event([m5])
    res = queue_domain.send_outbox_mails(event=ev, mail_pks=[5], progress=None)
    assert res == {"count": 1}
    assert sent == [(5, None)]
