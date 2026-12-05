# V2-170 (send_outbox_mails) — Bộ test Hộp trắng (C2)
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


def test_c2_loop_zero_times(monkeypatch):
    # Phủ nhánh 2: L186->L194 (thoát vòng lặp ngay, 0 lần)
    monkeypatch.setattr(queue_domain, "send_draft", lambda *a, **kw: None)
    assert queue_domain.send_outbox_mails(event=_make_event([]), mail_pks=[]) == {"count": 0}


def test_c2_loop_without_progress(monkeypatch):
    # Phủ nhánh 1: L186->L187 (lặp) và nhánh 3: L191->L186 (progress Sai)
    sent = []
    monkeypatch.setattr(queue_domain, "send_draft", lambda m, requestor=None: sent.append(m.pk))
    ev = _make_event([SimpleNamespace(pk=1)])
    assert queue_domain.send_outbox_mails(event=ev, mail_pks=[1], progress=None) == {"count": 1}
    assert sent == [1]


def test_c2_loop_with_progress_and_exception(monkeypatch):
    # Phủ nhánh 1: L186->L187 (lặp 2 lần), nhánh except L189-190, và nhánh 4: L191->L192 (progress Đúng)
    logged = []
    prog = []

    def fake_send(m, requestor=None):
        if m.pk == 1:
            raise ValueError("fail")

    monkeypatch.setattr(queue_domain, "send_draft", fake_send)
    monkeypatch.setattr(queue_domain.logger, "exception", lambda msg, pk: logged.append((msg, pk)))
    ev = _make_event([SimpleNamespace(pk=1), SimpleNamespace(pk=2)])
    res = queue_domain.send_outbox_mails(
        event=ev, mail_pks=[1, 2], progress=lambda c, t: prog.append((c, t))
    )
    assert res == {"count": 2}
    assert logged == [("Failed to send mail %d", 1)]
    assert prog == [(1, 2), (2, 2)]
