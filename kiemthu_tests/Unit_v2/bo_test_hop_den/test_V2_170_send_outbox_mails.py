"""V2-170 (send_outbox_mails) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): mail_pks (số mail DRAFT khớp trong event.queued_mails), `mail_pks` (số mail `DRAFT` khớp trong `event.queued_mails`)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): progress, requestor
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.mail.domain import queue as queue_domain

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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
